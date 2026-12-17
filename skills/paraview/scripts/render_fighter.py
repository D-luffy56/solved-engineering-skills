from paraview.simple import *
import argparse
from pathlib import Path
from math import cos, sin, pi
import vtk

parser = argparse.ArgumentParser(description="Render the illustrative twin-tail fighter and export its colored surface.")
parser.add_argument("output_directory", type=Path, help="Directory for the PNG and VTP files")
out = parser.parse_args().output_directory.resolve()
out.mkdir(parents=True, exist_ok=True)
points = vtk.vtkPoints()
faces = vtk.vtkCellArray()
colors = vtk.vtkUnsignedCharArray()
colors.SetName("Paint")
colors.SetNumberOfComponents(3)
skin = (153, 170, 184)
panel = (123, 143, 161)
light = (188, 201, 208)
dark = (63, 79, 94)
glass = (39, 76, 95)
trim = (211, 113, 58)

def vertex(p):
    return points.InsertNextPoint(*p)

def face(ids, color):
    faces.InsertNextCell(len(ids))
    for i in ids:
        faces.InsertCellPoint(i)
    colors.InsertNextTuple3(*color)

def loft(rings, paint):
    ids = [[vertex(p) for p in ring] for ring in rings]
    n = len(ids[0])
    for k in range(len(ids)-1):
        for j in range(n):
            h = (j+1) % n
            face([ids[k][j], ids[k][h], ids[k+1][h], ids[k+1][j]], paint(k,j))
    face(ids[0][::-1], paint(0,0))
    face(ids[-1], paint(len(ids)-2,0))

def body(rows, paint, yc=0, power=1.0, samples=80):
    def rounded(a):
        return (1 if a>=0 else -1)*abs(a)**power
    rings = [[(x,yc+w*rounded(cos(2*pi*j/samples)),z+h*rounded(sin(2*pi*j/samples)))
              for j in range(samples)] for x,w,z,h in rows]
    loft(rings, paint)

body([(-9,.012,.01,.012),(-8.7,.13,.03,.12),(-8.0,.32,.07,.27),
      (-7.1,.53,.09,.43),(-6.4,.64,.10,.53),(-5.7,.71,.12,.59),
      (-4.7,.79,.17,.65),(-3.6,.93,.18,.72),(-2.6,1.18,.16,.76),
      (-1.1,1.53,.12,.77),(.8,1.80,.06,.67),(2.9,1.78,.01,.52),
      (4.7,1.60,.01,.42),(6.2,1.36,.02,.34),(6.8,1.12,.04,.22)],
     lambda k,j: (117,137,154) if k<3 else skin, power=.88)

# The canopy rim and the glazing use overlapping shells for a continuous sill.
canopy=[(-6.38,.04,.51,.025),(-6.03,.33,.59,.17),(-5.57,.51,.65,.39),
        (-5.0,.59,.71,.53),(-4.80,.605,.72,.54),(-4.73,.61,.73,.54),
        (-4.25,.60,.75,.49),(-3.68,.52,.77,.36),(-3.15,.35,.81,.17),
        (-2.84,.04,.84,.02)]
body([(x,1.07*w,z-.055,h*.91) for x,w,z,h in canopy],lambda k,j:dark)
body(canopy,lambda k,j: dark if k==4 else glass)

for side in [-1,1]:
    # Painted lifting surfaces have a curved crown and a crisp trailing edge.
    def surface(rows, vertical=False):
        rings=[]
        for span,le,te,z,half in rows:
            cross=[(0,0),(.08,.66),(.3,1),(.65,.64),(.78,.43),
                   (.79,.41),(.99,.045),(1,0),(.66,-.37),(.26,-.51),(.05,-.27)]
            if vertical:
                rings.append([(le+t*(te-le),side*(z+half*v),span) for t,v in cross])
            else:
                rings.append([(le+t*(te-le),side*span,z+half*v) for t,v in cross])
        loft(rings, lambda k,j: trim if k==len(rows)-2 else
             (dark if j==4 and k>=1 else panel if j in (5,6) and k>=1 else skin))
    surface([(.70,-4.8,5.15,.00,.35),(1.75,-2.2,5.10,.03,.28),
             (3.45,.05,5.05,.03,.19),(5.85,2.66,4.96,.10,.12),
             (6.22,3.08,4.89,.12,.08),(6.32,3.19,4.85,.12,.06)])
    surface([(1.10,3.75,7.0,.04,.20),(1.85,4.36,7.40,.06,.17),
             (3.62,6.15,7.76,.11,.08),(3.77,6.32,7.75,.13,.045)])
    surface([(.18,2.2,6.84,1.25,.18),(.85,2.87,6.55,1.47,.15),
             (2.72,4.92,6.14,2.06,.07),(2.87,5.12,6.13,2.11,.05),
             (2.96,5.23,6.12,2.13,.035)],True)
    # Dark recessed intake faces, with a narrow metal lip at the rim.
    yc=side*.99
    body([(-3.25,.46,-.22,.41),(-3.12,.54,-.21,.47),
          (-2.1,.56,-.18,.52),(.3,.59,-.13,.60),(3.25,.61,-.08,.61),
          (5.6,.62,-.08,.59),(6.50,.58,-.08,.55)],
         lambda k,j: light if k==0 else skin,yc,.67)
    body([(-3.265,.414,-.22,.358),(-3.253,.417,-.22,.362)],
         lambda k,j:(37,49,62),yc,.67)
    body([(6.39,.60,-.08,.57),(6.54,.62,-.08,.58),
          (6.61,.62,-.08,.58),(7.18,.51,-.08,.50)],
         lambda k,j: dark if k==1 else (90+(j//4%2)*19,103+(j//4%2)*17,112+(j//4%2)*17),yc)
    body([(7.182,.45,-.08,.446),(7.187,.45,-.08,.446)],lambda k,j:(41,49,56),yc)

mesh=vtk.vtkPolyData()
mesh.SetPoints(points)
mesh.SetPolys(faces)
mesh.GetCellData().SetScalars(colors)
normals=vtk.vtkPolyDataNormals()
normals.SetInputData(mesh)
normals.AutoOrientNormalsOn()
normals.SetFeatureAngle(48)
normals.Update()
writer=vtk.vtkXMLPolyDataWriter()
writer.SetFileName(str(out/"Fighter_Aircraft.vtp"))
writer.SetInputConnection(normals.GetOutputPort())
assert writer.Write()

aircraft=XMLPolyDataReader(FileName=[str(out/"Fighter_Aircraft.vtp")])
view=CreateView("RenderView")
view.ViewSize=[1800,1080]
view.UseColorPaletteForBackground=0
view.BackgroundColorMode="Gradient"
view.Background=[.11,.155,.19]
view.Background2=[.22,.29,.345]
view.OrientationAxesVisibility=0
view.UseFXAA=1
rep=Show(aircraft,view)
ColorBy(rep,("CELLS","Paint"))
rep.MapScalars=0
rep.SetScalarBarVisibility(view,False)
rep.Ambient=.21
rep.Diffuse=.81
rep.Specular=.34
rep.SpecularPower=32
Render(view)
ResetCamera(view)
view.CameraParallelProjection=1
view.CameraFocalPoint=[-.35,0,.25]
view.CameraPosition=[-16.35,-31,23.25]
view.CameraViewUp=[0,0,1]
view.CameraParallelScale=5.90
Render(view)
SaveScreenshot(str(out/"Fighter_Aircraft.png"),view,ImageResolution=[1800,1080])

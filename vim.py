import os
import hou
import sys
from PySide6.QtWidgets import QMessageBox, QFileDialog,QLabel, QMenu, QApplication, QGraphicsView, QGraphicsScene, QGraphicsItem, QVBoxLayout, QHBoxLayout, QPushButton, QWidget,QFrame,QSpinBox
from PySide6.QtGui import QIcon,QPainter,QColor,QPen,QImage,QPixmap,QBrush
from PySide6.QtCore import Qt,QRectF,QRect,QSize ,QSize
def set_keyframe(attr,frame,valor):
    ctrl = hou.node("/obj/simplefemale1")
    kf = hou.Keyframe()
    kf.setFrame(frame)      # frajhme donde cae el key
    kf.setValue(valor)      # valor en ese frame
    ctrl.parm(attr).setKeyframe(kf)
def select_ctrl(control):
    character = "simplefemale1"
    path = f"/obj/{character}/ctrl_{control}"
    ctrl_node = hou.node(path)
    hou.clearAllSelected()
    ctrl_node.setSelected(True)

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        main_layout = QVBoxLayout()
        self.value_default = [-0.6,90]
        self.rut=None
        self.rangex = 0
        self.special_attr = 0
        self.control_rig = ["cog","cog"]
        self.lista_keys = []
        self.frame_range = [1,5]

        self.setWindowFlags(self.windowFlags() | Qt.WindowStaysOnTopHint)
        # Crear layout superior con botone
        self.force_value= 50
        self.switch_mode=1
        self.value_start="none"
        layout_1 = QHBoxLayout()
        top_layout = QHBoxLayout()
        self.button = QPushButton("anime")
        label_title1=QLabel("force")
        self.label_force=QLabel("50")
        label_por=QLabel("%")
        label_title2=QLabel("Axis")
        self.label_axis=QLabel(self)
        self.label_axis.setText("translatey")

        label_title3=QLabel("Range:")
        self.label_frame=QLabel("---")
        label_title4=QLabel("Mode")
        self.label_mode=QLabel("scale")

        label_title5=QLabel("reset")
        self.label_reset=QLabel("default")
        separador=QFrame()
        self.label_bone=QLabel("cog")
        
        label_title1.setStyleSheet("font-weight: bold;") # Apply stylesheet directly
        label_title2.setStyleSheet("font-weight: bold;") # Apply stylesheet directly
        label_title3.setStyleSheet("font-weight: bold;") # Apply stylesheet directly
        label_title4.setStyleSheet("font-weight: bold;") # Apply stylesheet directly
        label_title5.setStyleSheet("font-weight: bold;") # Apply stylesheet directly
        layout_1.addWidget(label_title5)
        layout_1.addWidget(self.label_reset)
        layout_1.addWidget(separador)
        layout_1.addWidget(self.label_bone)
        layout_1.addWidget(self.button)
        top_layout.addWidget(label_title1)
        top_layout.addWidget(self.label_force)
        top_layout.addWidget(label_por)
        top_layout.addWidget(label_title2)

        top_layout.addWidget(self.label_axis)
        top_layout.addWidget(label_title3)
        top_layout.addWidget(self.label_frame)
        top_layout.addWidget(label_title4)
        top_layout.addWidget(self.label_mode)

       # main_layout.addWidget(self.view)
        main_layout.addLayout(layout_1)
        main_layout.addLayout(top_layout)
        self.setLayout(main_layout)

        self.closeEvent = self.cerrando
        self.setWindowTitle("houdini")
        self.button.keyPressEvent = self.treeKeyPressEvent
        self.button.setFocus()
        
    def treeKeyPressEvent(self, event):
        key = event.key()
        if key == Qt.Key_R:
            self.openServ("copy_keys")
            self.label_mode.setText("copy_keys")
            
        if key == Qt.Key_F:
            self.openServ("paste_keys")
            self.label_mode.setText("paste_keys")
        if key == Qt.Key_C:
            frame_actual = hou.frame()
            self.frame_range[1] = frame_actual 
            self.label_frame.setText(f"{self.frame_range[0]}-{self.frame_range[1]}")
            self.openServ("end_range")

        if key == Qt.Key_X:
            frame_actual = hou.frame()
            self.frame_range[0] = frame_actual
            self.rangex = 1 
            self.label_frame.setText(f"{self.frame_range[0]}--")
                    
        if key == Qt.Key_Q:
            self.label_axis.setText("translatex")
            self.special_attr =0
        if key == Qt.Key_W:
            self.label_axis.setText("translatey")
        if key == Qt.Key_E:
            self.label_axis.setText("translatez")
        if key == Qt.Key_T:
            if self.special_attr ==0:
                self.label_axis.setText("rotatex")
            else : 
                self.label_axis.setText(f"rotate{self.special_attr}x")
        if key == Qt.Key_G:
            if self.special_attr ==0:
                self.label_axis.setText("rotatey")
            else : 
                self.label_axis.setText(f"rotate{self.special_attr}y")
        if key == Qt.Key_V:
            if self.special_attr ==0:
                self.label_axis.setText("rotatez")
            else : 
                self.label_axis.setText(f"rotate{self.special_attr}z")
 
        if key == Qt.Key_O:
            if self.switch_mode==1: 
                self.force_value=0
                self.label_force.setText("0")
            if self.switch_mode==2: 
                self.control_rig = ["FK_hand_left","handleft"]
                self.label_bone.setText(self.control_rig[0])
                self.openServ("select")

            if self.switch_mode==3: 
                self.control_rig = ["FK_hand_right","handright"]
                self.label_bone.setText(self.control_rig[0])
                self.openServ("select")


        if key == Qt.Key_P:
            if self.switch_mode==1: 
                self.force_value=33.33
                self.label_force.setText("33")
            if self.switch_mode==2: 
                self.control_rig = ["FK_forearm_left","forearmleft"]
                self.label_bone.setText(self.control_rig[0])
                self.openServ("select")

            if self.switch_mode==3: 
                self.control_rig = ["FK_forearm_right","forearmright"]
                self.label_bone.setText(self.control_rig[0])
                self.openServ("select")

        if key == Qt.Key_L:
            if self.switch_mode==1: 
                self.force_value=50
                self.label_force.setText("50")
            if self.switch_mode==2: 
                self.control_rig = ["FK_upperarm_left","upperarmleft"]
                self.label_bone.setText(self.control_rig[0])
                self.openServ("select")

            if self.switch_mode==3: 
                self.control_rig = ["FK_upperarm_right","upperarmright"]
                self.label_bone.setText(self.control_rig[0])
                self.openServ("select")
        if key == Qt.Key_Y:
            if self.switch_mode==1: 
                self.force_value=66.66
                self.label_force.setText("66")
            elif self.switch_mode==2: 
                self.control_rig = ["IK_foot_left","ikfootleft"]
                self.label_bone.setText(self.control_rig[0])
                self.openServ("select")

            elif self.switch_mode==3: 
                self.control_rig = ["IK_foot_right","ikfootright"]
                self.label_bone.setText(self.control_rig[0])
                self.openServ("select")


        if key == Qt.Key_U:
            if self.switch_mode==1: 
                self.force_value=100
                self.label_force.setText("100")
            elif self.switch_mode==2: 
                self.control_rig = ["IK_leg_twist_left","ikleglefttwist"]
                self.label_bone.setText(self.control_rig[0])
                self.openServ("select")

            elif self.switch_mode==3: 
                self.control_rig = ["IK_leg_twist_right","iklegrighttwist"]
                self.label_bone.setText(self.control_rig[0])
                self.openServ("select")

        if key == Qt.Key_K:
            if self.switch_mode==1: 
                self.force_value=200
                self.label_force.setText("200")
            if self.switch_mode==2: 
                self.control_rig = ["FK_spine_3","spine"]
                self.label_bone.setText(self.control_rig[0])
                self.special_attr = 3
                self.openServ("select")


        if key == Qt.Key_H:
            if self.switch_mode==1: 
                self.openServ("twMach")
                self.label_mode.setText("twMach")
            if self.switch_mode==2: 
                self.control_rig = ["hips","hips"]
                self.label_bone.setText(self.control_rig[0])
                self.openServ("select")
   
        if key == Qt.Key_J:
            if self.switch_mode==1: 
                self.openServ("scale")
                self.label_mode.setText("scale")
            if self.switch_mode==2: 
                self.control_rig = ["FK_spine_2","spine"]
                self.label_bone.setText(self.control_rig[0])
                self.special_attr = 2
                self.openServ("select")
            
        if key == Qt.Key_Backspace:
            if self.switch_mode==1: 
                frame_actual = hou.frame()
                hou.setFrame(frame_actual + 1)   # mueve el timeline al frame 55
            elif self.switch_mode==2: 
                self.control_rig = ["head","head"]
                self.label_bone.setText(self.control_rig[0])
                self.openServ("select")
        if key == Qt.Key_Space:
            if self.switch_mode==1: 
                frame_actual = hou.frame()
                hou.setFrame(frame_actual - 1)
            elif self.switch_mode==2: 
                self.control_rig = ["cog","cog"]
                self.label_bone.setText(self.control_rig[0])
                self.openServ("select")
            
        if key == Qt.Key_A:
            mode= self.label_reset.text()
            self.openServ(mode)
        if key == Qt.Key_S:
            if self.label_reset.text() == "local":
                self.label_reset.setText("all")
            else:
                self.label_reset.setText("local")
                

        if key == Qt.Key_D:
            self.openServ("default")
            self.label_reset.setText("default")

        if key == Qt.Key_M:
            if self.switch_mode==1: 
                self.openServ("negativo")
                self.label_mode.setText("negat")
            elif self.switch_mode==2: 
                self.control_rig = ["head","head"]
                self.label_bone.setText(self.control_rig[0])
                self.openServ("select")
            elif self.switch_mode==3: 
                self.control_rig = ["head","head"]
                self.label_bone.setText(self.control_rig[0])
                self.openServ("select")
 
            
        if key == Qt.Key_B:
            if self.switch_mode==1: 
                pass
            elif self.switch_mode==2: 
                self.control_rig = ["neck","neck"]
                self.label_bone.setText(self.control_rig[0])
                self.openServ("select")

        if key == Qt.Key_N:
            self.openServ("delete")
            self.label_mode.setText("delete")

        if key == Qt.Key_I:
            self.switch_mode=1
            self.button.setText("anime")            
            self.button.setStyleSheet("background-color: rgb(23, 150, 70);") # Sets background to red
        if key == Qt.Key_Semicolon:
            self.switch_mode=2
            self.button.setText("L_bone")            
            self.button.setStyleSheet("background-color: rgb(113, 50,223);") # Sets background to red
        if key == Qt.Key_Tab:
            self.switch_mode=3
            self.button.setText("R_bone")            
            self.button.setStyleSheet("background-color: rgb(223, 70,13);") # Sets background to red
        
    def cerrando(self, event):
        try:
            cerrPort("cerrar")
        except:
            pass
        event.accept()
    
    def openServ(self,mode):
        force = str(self.force_value)
        axis = self.label_axis.text()
        typex = self.label_reset.text()
        bone_piker= self.control_rig[1]
        bone = hou.node("/obj/simplefemale1")
        frame_actual = hou.frame()
        if mode == "default":
            if axis[0] == "t":
                bone.parm(f"{bone_piker}{axis}").set(self.value_default[0])
                set_keyframe(f"{bone_piker}{axis}",frame_actual,self.value_default[0])
            else :
                bone.parm(f"{bone_piker}{axis}").set(self.value_default[1])
                set_keyframe(f"{bone_piker}{axis}",frame_actual,self.value_default[1])

        elif mode == "select":
            select_ctrl(self.control_rig[0])
        elif mode == "all":
            ax = ["rotatex","rotatey","rotatez"]
            for i in ax:
                bone.parm(f"{bone_piker}{i}").set(0)
                set_keyframe(f"{bone_piker}{i}",frame_actual,0)
            try:
                ax = ["translatex","translatey","translatez"]
                for i in ax:
                    bone.parm(f"{bone_piker}{i}").set(0)
                    set_keyframe(f"{bone_piker}{i}",frame_actual,0)
            except:
                pass
        elif mode == "local":
            bone.parm(f"{bone_piker}{axis}").set(0)
            set_keyframe(f"{bone_piker}{axis}",frame_actual,0)
        elif mode == "copy_keys":
            if self.rangex == 0:
                if typex == "local":
                    self.local_valor = bone.parm(f"{bone_piker}{axis}").eval()
        elif mode == "end_range":
            if typex == "local":
                ctrl = hou.node("/obj/simplefemale1")
                parm = ctrl.parm(f"{bone_piker}{axis}")
                all_keys = parm.keyframes()
                keys_rango = [k for k in all_keys if self.frame_range[0] <= k.frame() <= self.frame_range[1]]
                self.lista_keys = [(k.frame(), k.value()) for k in keys_rango]

        elif mode == "paste_keys":
            frame_actual = hou.frame()
            if self.rangex == 0:
                if typex == "local":
                    set_keyframe(f"{bone_piker}{axis}",frame_actual,self.local_valor)
            else:
                if typex == "local":
                    offset = frame_actual - self.frame_range[0] 
                    for i in self.lista_keys :
                        set_keyframe(f"{bone_piker}{axis}",i[0] + offset,i[1])
                    self.lista_keys = []
                    self.rangex = 0
                    self.label_frame.setText("---")
        elif mode == "negativo":
            if typex == "local":
                local_valor = bone.parm(f"{bone_piker}{axis}").eval()
                negati = local_valor*-1 
                bone.parm(f"{bone_piker}{axis}").set(negati)
                set_keyframe(f"{bone_piker}{axis}",frame_actual,negati)
        elif mode == "delete":
            frame_actual = hou.frame()
            if self.rangex == 0:
                if typex == "local":
                    bone.parm(f"{bone_piker}{axis}").deleteKeyframeAtFrame(frame_actual)
            else:
                if typex == "local":
                    for i in self.lista_keys :
                        bone.parm(f"{bone_piker}{axis}").deleteKeyframeAtFrame(i[0])
                    self.lista_keys = []
                    self.rangex = 0
                    self.label_frame.setText("---")

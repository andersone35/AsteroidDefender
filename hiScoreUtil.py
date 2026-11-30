from PyQt5.QtWidgets import (QWidget, 
                             QPushButton, 
                             QLabel, 
                             QVBoxLayout, 
                             QHBoxLayout, 
                             QLineEdit,
                             QListWidget)

class PasswordBox(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Authentication")

        layout = QVBoxLayout()
        self.message = QLabel("Enter the password:")
        layout.addWidget(self.message)
        self.textField = QLineEdit()
        self.textField.setEchoMode(QLineEdit.EchoMode.Password)
        layout.addWidget(self.textField)
        hbox = QHBoxLayout()
        self.okButton = QPushButton("Ok")
        self.okButton.clicked.connect(self.enter)
        hbox.addWidget(self.okButton)
        self.canButton = QPushButton("Cancel")
        self.canButton.clicked.connect(self.cancel)
        hbox.addWidget(self.canButton)
        layout.addLayout(hbox)
        self.setLayout(layout)
        self.clr_to_edit = False
        self.cancel_pw_box = False

    def enter(self):
        pw = self.textField.text()
        if pw == 'spaceballs':
            self.clr_to_edit = True
        else:
            self.message.setText("Authentication failed.  Please try again...")

    def cancel(self):
        self.cancel_pw_box = True

class HiScoreBox(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Manage High Scores")

        hbox = QHBoxLayout()
        self.lst = QListWidget()
        hslst = []
        try:
            infile = open("C:/ProgramResources/AsteroidDefender/high_scores/high_scores.csv", 'r')
            fline = infile.readline()
            while fline != '':
                hslst.append(fline.replace('\n', ''))
                fline = infile.readline()
            infile.close()
        except:
            pass
        self.lst.addItems(hslst)
        hbox.addWidget(self.lst)
        vbox = QVBoxLayout()
        
        chng_nm_but = QPushButton("Change Name")
        chng_nm_but.clicked.connect(self.chng_nm_clk)
        vbox.addWidget(chng_nm_but)

        self.new_nm_lab = QLabel("New Name:")
        self.new_nm_lab.hide()
        vbox.addWidget(self.new_nm_lab)

        self.new_nm_fld = QLineEdit()
        self.new_nm_fld.hide()
        vbox.addWidget(self.new_nm_fld)

        self.conf_nm_but = QPushButton("Confirm")
        self.conf_nm_but.clicked.connect(self.conf_nm_clk)
        self.conf_nm_but.hide()
        vbox.addWidget(self.conf_nm_but)
        
        del_ent_but = QPushButton("Delete Entry")
        del_ent_but.clicked.connect(self.del_ent_clk)
        vbox.addWidget(del_ent_but)
        
        del_all_but = QPushButton("Delete All")
        del_all_but.clicked.connect(self.del_all_clk)
        vbox.addWidget(del_all_but)

        done_but = QPushButton("Done")
        done_but.clicked.connect(self.done_but_clk)
        vbox.addWidget(done_but)

        hbox.addLayout(vbox)
        self.setLayout(hbox)

        self.done_editing = False

    def chng_nm_clk(self):
        cur_it = self.lst.currentItem()
        txt = cur_it.text()
        txtlst = txt.split(',')
        nm = txtlst[0]
        self.new_nm_lab.show()
        self.new_nm_fld.show()
        self.new_nm_fld.setText(nm)
        self.conf_nm_but.show()

    def conf_nm_clk(self):
        cur_it = self.lst.currentItem()
        txt = cur_it.text()
        txtlst = txt.split(',')
        nm = txtlst[0]
        newtxt = txt.replace(nm, self.new_nm_fld.text())
        cur_it.setText(newtxt)
        self.new_nm_lab.hide()
        self.new_nm_fld.hide()
        self.conf_nm_but.hide()

    def del_ent_clk(self):
        sel = self.lst.selectedItems() ## list of items
        for item in reversed(sel):
            row = self.lst.row(item)
            taken_item = self.lst.takeItem(row)
            del taken_item

    def del_all_clk(self):
        ct = self.lst.count()
        for i in reversed(range(0, ct)):
            taken_item = self.lst.takeItem(i)
            del taken_item

    def done_but_clk(self):
        outfile = open('C:/ProgramResources/AsteroidDefender/high_scores/high_scores.csv', 'w')
        ct = self.lst.count()
        for i in range(0, ct):
            item = self.lst.item(i)
            outfile.write(item.text() + '\n')
        outfile.close()
        self.done_editing = True


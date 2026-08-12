from GUITemplate import GUITemplate
import createSaveFile

if __name__ == "__main__":
    
    createSaveFile.createNewFile()
    
    mainWindow = GUITemplate()
    mainWindow.start()

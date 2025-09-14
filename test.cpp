d;d;d;ddddddd;dddddasda;ssssssdasdadaadas;;;;#define STB_IMAGE_WRITE_IMPLEMENTATION
#include "stb_image_write.h"

#include <X11/Xlib.h>
#include <X11/Xutil.h>
#include <iostream>
j;;;;;;;;;
#include <fstream>
#include <nlohmann/json.hpp>;asq

int main() {
    std::string path = "/home/manutip/Documents/test/capture_qt/dataCapture.json";
    int x = 300;
    int y = 300;
    int width = 400;
    int height = 400;
    std::string pathx= "/home/manutip/Documents/test/capture_qt";
    std::string name_file= "manuel_qt";
    
    std::ifstream file(path);
    if (!file.is_open()) {
        std::cerr << "No se pudo abrir el archivo JSON." << std::endl;
        return 1;
    }
    nlohmann::json j;
    file >> j;
    // Verifica si contiene la clave "xpos"
    if (j.contains("xpos")) {
        x = j["xpos"];
        y = j["ypos"];
        width = j["width"];
        height = j["height"];
        pathx = j["xpath"];
        name_file = j["name"];
        std::cout << "xpos: " << j["xpos"] << std::endl;
    } else {
        std::cout << "La clave 'xpos' no se encontró en el archivo JSON." << std::endl;
    }
    // activar capturar de imagen
    
    Display* display = XOpenDisplay(nullptr);
    if (!display) {
        std::cerr << "No se pudo abrir la pantalla X11.\n";
        return 1;
    }
    Window root = DefaultRootWindow(display);
    // Región a capturar

    XImage* img = XGetImage(display, root, x, y, width, height, AllPlanes, ZPixmap);
    if (!img) {
        std::cerr << "No se pudo capturar la imagen.\n";
        XCloseDisplay(display);
        return 1;
    }
    // Convertir BGRA a RGB
    unsigned char* data = new unsigned char[width * height * 3];
    for (int i = 0; i < width * height; ++i) {
        data[i * 3 + 0] = img->data[i * 4 + 2]; // R
        data[i * 3 + 1] = img->data[i * 4 + 1]; // G
        data[i * 3 + 2] = img->data[i * 4 + 0]; // B
    }
    // Guardar PNG
    std::string fullpath= pathx+"/"+name_file+".png";
    const char* filename =fullpath.c_str();
    if (!stbi_write_png(filename, width, height, 3, data, width * 3)) {
        std::cerr << "Error al guardar la imagen.\n";
    } else {
        std::cout << "Captura manuel en: " << filename << std::endl;
    }
    delete[] data;
    XDestroyImage(img);
    XCloseDisplay(display);
    return 0;
}

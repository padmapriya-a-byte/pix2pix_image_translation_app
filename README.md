# 📌 Image-to-Image Translation using pix2pix (CGAN)

## 📌 Prodigy InfoTech – Generative AI Internship (Task-04)

---

## 📌 Task Objective
The objective of this task is to understand and demonstrate **image-to-image translation** using a **Conditional Generative Adversarial Network (CGAN)** known as **pix2pix**.  
This task focuses on learning how paired images are used to transform an input image into a corresponding output image.

---

## 🛠 Tools & Technologies Used
- Python  
- Google Colab (GPU Environment)  
- TensorFlow  
- pix2pix (Conditional GAN)  
- Flask  
- HTML  
- CSS  

---

## 📂 Project Description
In this project, the **pix2pix CGAN architecture** is used to perform image-to-image translation.  
The model learns a mapping between an **input image domain** (such as sketches, edge-like or black-and-white images) and a **target output domain**.

Due to the high computational requirements of CGAN models, the pix2pix model inference was executed in a **GPU-enabled environment using Google Colab**.  
The generated input-output image pairs are then showcased through a **Flask-based web application**, where users can upload an input image and view the corresponding translated output image.

---

## 🔄 Workflow
1. Create multiple input images (sketch / edge-like images)
2. Generate corresponding output images using the pix2pix generator in Google Colab
3. Save paired input and output images
4. Build a Flask web application in VS Code
5. Upload an input image through the web interface
6. Display the corresponding output image to demonstrate image-to-image translation

---

## 🚀 Features
- Image upload functionality
- Dynamic input image preview
- Corresponding output image display
- Clean and interactive user interface
- Demonstrates pix2pix CGAN workflow clearly

---

## 🧠 Key Learning Outcomes
- Understanding Conditional GANs (CGANs)
- Knowledge of pix2pix architecture and workflow
- Practical exposure to image-to-image translation
- Experience integrating AI outputs into a web application
- Understanding real-world limitations of deploying GANs

---

## 📌 Note
pix2pix performs **domain-specific image-to-image translation** and does not generalize to arbitrary images without appropriate paired training data.  
Model inference was performed in a GPU environment, and this web application is created to **demonstrate the concept and workflow** of pix2pix image translation.

---

## 📎 Author
Padmapriya.V

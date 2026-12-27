import streamlit as st
import tensorflow as tf
import numpy as np
import pandas as pd

# Disease information database
@st.cache_data
def load_disease_info():
    # Create a dictionary with disease information for each class
    disease_info = {
        'Apple___Apple_scab': {
            'name': 'Apple Scab',
            'description': 'A fungal disease caused by Venturia inaequalis affecting apple trees.',
            'symptoms': 'Dark olive-green spots on leaves that later turn brown with a velvety texture. Infected fruits develop similar spots and may become deformed.',
            'treatment': 'Apply fungicides early in the growing season. Prune infected branches and remove fallen leaves.',
            'prevention': 'Plant resistant varieties, ensure good air circulation, apply protective fungicides before infection periods.'
        },
        'Apple___Black_rot': {
            'name': 'Apple Black Rot',
            'description': 'Caused by the fungus Botryosphaeria obtusa, affecting apple trees and other fruit trees.',
            'symptoms': 'Circular purple spots on leaves, rotting fruit with black concentric rings, and cankers on branches.',
            'treatment': 'Remove infected plant parts, apply appropriate fungicides, and ensure proper pruning.',
            'prevention': 'Maintain tree vigor, prune during dry weather, remove mummified fruits, and apply dormant sprays.'
        },
        'Apple___Cedar_apple_rust': {
            'name': 'Cedar Apple Rust',
            'description': 'A fungal disease caused by Gymnosporangium juniperi-virginianae that requires both apple trees and cedar trees to complete its life cycle.',
            'symptoms': 'Bright orange-yellow spots on leaves, deformed fruits, and premature fruit drop.',
            'treatment': 'Apply fungicides in spring, remove infected leaves, and avoid planting apple trees near cedar trees.',
            'prevention': 'Plant resistant varieties and maintain distance from cedar trees (alternate host).'
        },
        'Apple___healthy': {
            'name': 'Healthy Apple Tree',
            'description': 'This plant shows no signs of disease and appears healthy.',
            'symptoms': 'None - leaves are vibrant green without spots or lesions.',
            'treatment': 'No treatment needed.',
            'prevention': 'Continue good gardening practices like proper watering, fertilization, and pruning.'
        },
        'Blueberry___healthy':{
            'name': 'Healthy Blueberry',
'description': 'A healthy blueberry plant showing no signs of disease.',
'symptoms': 'None - leaves are green and vibrant, stems are sturdy, and fruit development is normal.',
'treatment': 'No treatment needed.',
'prevention': 'Maintain proper soil pH (4.5-5.5), ensure good drainage, and apply appropriate fertilizers.'
        },
# Cherry Diseases
'Cherry_(including_sour)___Powdery_mildew':{
    'name':'Cherry with Powdery Mildew',
    'description': 'A fungal disease caused by Podosphaera clandestina that affects cherry trees.',
    'symptoms': 'White powdery coating on leaves, shoots, and sometimes fruit. Leaves may curl and distort.',
    'treatment': 'Apply fungicides at the first sign of infection. Remove and destroy infected plant parts.',
    'prevention': 'Ensure good air circulation, avoid overhead irrigation, and plant resistant varieties.'
},
'Cherry_(including_sour)___healthy':{
    'name':'Healthy Cherry',
'description': 'A healthy cherry tree showing no signs of disease.',
'symptoms': 'None - leaves are green and vibrant, stems are sturdy, and fruit development is normal.',
'treatment': 'No treatment needed.',
'prevention': 'Maintain proper pruning, watering, and fertilization schedules.'
},
# Coconut Diseases
'Coconut_Healthy':{
    'name':'Healthy coconut',
'description': 'A healthy coconut palm showing no signs of disease.',
'symptoms': 'None - fronds are green and vibrant, trunk is sturdy, and fruit development is normal.',
'treatment': 'No treatment needed.',
'prevention': 'Proper watering, fertilization, and regular inspection for pests.'
},
'Coconut__Caterpillars':{
    'name':'Coconut with Caterpillars',
'description': 'Infestation by various caterpillar species that feed on coconut palm leaves.',
'symptoms': 'Skeletonized leaves, presence of caterpillars, webbing on fronds, and defoliation.',
'treatment': 'Apply appropriate insecticides, introduce natural predators, and manually remove caterpillars when possible.',
'prevention': 'Regular monitoring, maintaining natural predator populations, and preventive insecticide applications.'
},
'Coconut__DryingofLeaflets':{
    'name': 'Drying leaflets of coconut',
'description': 'A condition where coconut leaflets dry out, often due to drought stress or fungal infections.',
'symptoms': 'Leaflets turn brown and dry from the tips toward the base, giving a scorched appearance.',
'treatment': 'Ensure adequate irrigation, apply fungicides if a fungal cause is identified, and improve soil conditions.',
'prevention': 'Maintain proper irrigation schedules, especially during dry periods, and ensure good soil drainage.'
},
'Coconut__Flaccidity':{
    'name': 'Coconut with Flaccidity',
'description': 'A condition where coconut leaves lose turgidity and droop, often due to water stress or root problems.',
'symptoms': 'Wilting leaves, drooping fronds, and general lack of vigor.',
'treatment': 'Address underlying causes such as water stress, nutrient deficiencies, or root diseases.',
'pevention': 'Maintain proper irrigation and fertilization schedules, ensure good soil drainage.'
},
'Coconut__Leaflet':{
    'name':'A Coconut leaflet',
'description': 'A condition affecting individual leaflets of coconut palms.',
'symptoms': 'Discoloration, spotting, or deformation of individual leaflets while the rest of the frond remains healthy.',
'treatment': 'Identify and address the specific cause (nutrient deficiency, pest, or disease).',
'prevention': 'Regular monitoring and maintenance of plant health.'
},
'Coconut__Yellowing':{
    'name':'yellowing of coconut',
'description': 'A condition characterized by the yellowing of coconut palm fronds, often due to nutrient deficiencies or root issues.',
'symptoms': 'Progressive yellowing of fronds, starting from older leaves and moving to younger ones.',
'treatment': 'Address nutrient deficiencies, particularly magnesium, potassium, or iron. Improve soil conditions.',
'prevention': 'Regular soil testing and appropriate fertilization programs'
},

'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot':{
    'name':'Cecosspora on corn leaflet',
'description': 'A fungal disease caused by Cercospora zeae-maydis affecting corn plants.',
'symptoms':' Rectangular, grayish-brown to tan lesions that run parallel to leaf veins.',
'treatment': 'Apply fungicides if economically justified. Harvest early if severe infection occurs.',
'prevention': 'Plant resistant varieties, practice crop rotation, and manage residue through tillage.'
},
'Corn_(maize)___Common_rust_':{
'name':'Common Rust in Maize',
'description': 'A fungal disease caused by Puccinia sorghi affecting corn plants.',
'symptoms': 'Small, reddish-brown pustules on both leaf surfaces, which may turn black as they mature.',
'treatment': 'Apply fungicides if economically justified, especially for sweet corn.',
'prevention': 'Plant resistant varieties and monitor fields regularly.'
},
'Corn_(maize)___Northern_Leaf_Blight':{
    'name':'Nothern Leaf Nlight',
'description': 'A fungal disease caused by Exserohilum turcicum affecting corn plants.',
'symptoms': 'Large, cigar-shaped lesions that are grayish-green to tan in color.',
'treatment': 'Apply fungicides if economically justified. Practice crop rotation.',
'prevention': 'Plant resistant varieties, practice crop rotation, and manage residue through tillage.'
},
'Corn_(maize)___healthy':{
    'name':'Healthy Corn',
'description': 'A healthy corn plant showing no signs of disease.',
'symptoms': 'None - leaves are green and vibrant, stalks are sturdy, and ear development is normal.',
'treatment': 'No treatment needed.',
'prevention': 'Maintain proper fertilization, weed control, and irrigation practices.'
},
'Grape___Black_rot':{
    'name':'Black Rot in Grapes',
'description': 'A fungal disease caused by Guignardia bidwellii affecting grape vines.',
'symptoms': 'Circular lesions with dark borders on leaves, shriveled black fruit with distinctive concentric rings.',
'treatment': 'Apply fungicides early in the growing season. Remove infected plant parts.',
'prevention': 'Proper pruning for air circulation, remove infected plant material, and apply preventive fungicides.'
},
'Grape___Esca_(Black_Measles)':{
    'name':'Black Measles in Grape',
'description': 'A complex fungal disease affecting the vascular system of grape vines.',
'symptoms': 'Tiger-striped leaf patterns (yellow and green), black spots on fruit, and dieback of vine arms.',
'treatment': 'No effective treatment exists once symptoms appear. Remove and destroy infected vines.',
'prevention': 'Minimize vine stress, use clean pruning tools, and avoid pruning during wet conditions.'
},
'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)':{
'name':'Leaf Blight in Grapes',
'description': 'A fungal disease caused by Pseudocercospora vitis affecting grape leaves.',
'symptoms': 'Small, dark brown to black angular spots with yellow halos on leaves.',
'treatment': 'Apply fungicides early in the growing season. Remove infected plant parts.',
'prevention': 'Improve air circulation, practice good sanitation, and apply protective fungicides.'
},
'Grape___healthy':{
    'name':'Healthy Grape',
'description': 'A healthy grape vine showing no signs of disease.',
'symptoms': 'None - leaves are green and vibrant, vines are sturdy, and fruit development is normal.',
'treatment': 'No treatment needed.',
'prevention': 'Maintain proper pruning, training, and canopy management practices'},

'Mango_Anthracnose':{
    'name':'Mango with Anthracnose',
'description': 'A fungal disease caused by Colletotrichum gloeosporioides affecting mango trees.',
'symptoms': 'Black, sunken lesions on fruit, flowers, and leaves. Leaves show brown to black spots.',
'treatment': 'Apply fungicides during flowering and fruit development. Prune infected branches.',
'prevention': 'Maintain proper tree spacing, prune for good air circulation, and apply preventive fungicides.'
},
'Mango_Bacterial Canker':{
    'name':'Mango with Bacterial Canker',
'description': 'A bacterial disease caused by Xanthomonas campestris pv. mangiferaeindicae affecting mango trees.',
'symptoms': 'Raised, dark brown to black lesions on leaves, stems, and fruit with yellow halos.',
'treatment': 'Apply copper-based bactericides. Remove and destroy severely infected plant parts.',
'prevention': 'Use disease-free planting material, maintain proper spacing, and avoid overhead irrigation.'
},
'Mango_Cutting Weevil':{
    'name':'Mango with Cutting Weevil',
'description': 'An insect pest (Hypomeces squamosus) that damages mango trees.',
'symptoms': 'Notched leaf edges, stems with feeding damage, and declining tree vigor.',
'treatment': 'Apply appropriate insecticides. Use sticky traps for adult weevils.',
'prevention': 'Regular monitoring, proper sanitation, and preventive spraying.'
},
'Mango_Die Back':{
    'name':'Mango with Die Back',
'description': 'A fungal disease caused by Lasiodiplodia theobromae affecting mango trees.',
'symptoms': 'Progressive die back of twigs and branches from the tip downward. Leaves turn brown and remain attached.',
'treatment': 'Prune affected branches well below the infection site. Apply fungicides.',
'prevention': 'Maintain tree vigor through proper nutrition and watering. Avoid wounding trees.'
},

'Mango_Gall Midge':{
    'name':'Mango with Gall Midge',
'description': 'An insect pest (Procontarinia mangiferae) that causes galls on mango leaves.',
'symptoms': 'Wart-like protuberances on leaves, distorted leaf growth, and premature leaf drop.',
'treatment': 'Apply appropriate insecticides during flush periods. Remove and destroy heavily infested leaves.',
'prevention': 'Monitor for early signs of infestation, maintain tree vigor, and use preventive sprays.'

},
'Mango_Healthy':{
    'name':'Healthy Mango',
'description': 'A healthy mango tree showing no signs of disease.',
'symptoms': 'None - leaves are green and vibrant, branches are sturdy, and fruit development is normal.',
'treatment': 'No treatment needed.',
'prevention': 'Maintain proper watering, fertilization, and pruning practices.'
},
'Mango_Powdery Mildew':{
    'name':'Mango with Powdery Mildew',
'description': 'A fungal disease caused by Oidium mangiferae affecting mango trees.',
'symptoms': 'White powdery coating on leaves, flowers, and young fruit. Affected flowers and fruit may drop prematurely.',
'treatment': 'Apply sulfur-based fungicides at first signs of infection. Time applications with flower emergence.',
'prevention': 'Maintain proper tree spacing, prune for good air circulation, and apply preventive fungicides.'
},
'Mango_Sooty Mould':{
    'name':'Mango with Sooty Mold',
'description': 'A fungal growth ,that develops on honeydew secreted by insects like aphids, scales, and mealybugs.',
'symptoms': 'Black, sooty coating on leaves and stems that can be wiped off.',
'treatment': 'Control insect pests that produce honeydew. Wash affected areas with mild soap solution.',
'prevention': 'Monitor and control insect pests that produce honeydew.'
},

'Orange___Haunglongbing_(Citrus_greening)':{
    'name':'Citrus Greening',
'description': 'A bacterial disease caused by Candidatus Liberibacter spp., transmitted by citrus psyllids.',
'symptoms': 'Asymmetrical mottling of leaves, yellow shoots, stunted growth, and small, misshapen, bitter fruit.',
'treatment': 'No effective treatment exists. Remove and destroy infected trees.',
'prevention': 'Plant disease-free trees, control psyllid vectors, and regularly monitor for early symptoms.'
},
'Peach___Bacterial_spot':{
    'name':'Citrus Bacterial Spot',
'description': 'A bacterial disease caused by Xanthomonas axonopodis pv. citri affecting citrus trees.',
'symptoms':' Small, dark lesions on leaves that may fall out, creating a "shot-hole" appearance. Fruit shows sunken, dark lesions.',
'treatment': 'Apply copper-based bactericides early in the growing season. Remove infected plant parts.',
'prevention': 'Plant resistant varieties, maintain proper tree spacing, and avoid overhead irrigation.',
},
'Peach___healthy':{
    'name':'Healthy Peach',
'description': 'A healthy peach tree showing no signs of disease.',
'symptoms': 'None - leaves are green and vibrant, branches are sturdy, and fruit development is normal.',
'treatment': 'No treatment needed.',
'prevention': 'Maintain proper pruning, fertilization, and irrigation practices.'
},

'Pepper,_bell___Bacterial_spot':{
    'name': 'Bacterial Spot in Pepper',
'description': 'A bacterial disease caused by Xanthomonas campestris pv. vesicatoria affecting pepper plants.',
'symptoms': 'Small, dark, water-soaked spots on leaves and fruit that may develop yellow halos.',
'treatment': 'Apply copper-based bactericides early in the growing season. Remove infected plant parts.',
'prevention': 'Use disease-free seeds and transplants, practice crop rotation, and avoid overhead irrigation.'
},
'Pepper,_bell___healthy':{
    'name': 'Healthy Pepper',
'description': 'A healthy bell pepper plant showing no signs of disease.',
'symptoms': 'None - leaves are green and vibrant, stems are sturdy, and fruit development is normal.',
'treatment': 'No treatment needed.',
'prevention': 'Maintain proper spacing, irrigation, and fertilization practices.'
},
'Potato___Early_blight':{
    'name': 'Early Blight in Potato',
'description': 'A fungal disease caused by Alternaria solani affecting potato plants.',
'symptoms': 'Dark brown to black concentric rings forming target-like patterns on lower leaves, eventually spreading upward.',
'treatment': 'Apply fungicides early in the growing season. Remove infected plant parts.',
'prevention': 'Plant certified disease-free seed potatoes, practice crop rotation, and maintain proper plant spacing.'
},
'Potato___Late_blight':{
    'name': 'Late Blight in Potato',
'description': 'A water mold caused by Phytophthora infestans affecting potato plants.',
'symptoms': 'Dark, water-soaked lesions on leaves and stems, white fungal growth on leaf undersides, and rotting tubers.',
'treatment': 'Apply fungicides preventively. Remove and destroy infected plant parts immediately.',
'prevention': 'Plant resistant varieties, use certified disease-free seed potatoes, and avoid overhead irrigation.'
},
'Potato___healthy':{
    'name': 'Healthy Potato',
'description': 'A healthy potato plant showing no signs of disease.',
'symptoms': 'None - leaves are green and vibrant, stems are sturdy, and tuber development is normal.',
'treatment':'No treatment needed.',
'prevention': 'Maintain proper spacing, irrigation, and fertilization practices.'
},

'Raspberry___healthy':{
    'name': 'Healthy Raspberry',    
'description': 'A healthy raspberry plant showing no signs of disease.',
'symptoms': 'None - leaves are green and vibrant, canes are sturdy, and fruit development is normal.',
'treatment': 'No treatment needed.',
'prevention': 'Maintain proper spacing, pruning, and trellising practices.'
},

'Soybean___healthy':{
    'name': 'Healthy Soybean',
'description': 'A healthy soybean plant showing no signs of disease.',
'symptoms': 'None - leaves are green and vibrant, stems are sturdy, and pod development is normal.',
'treatment': 'No treatment needed.',
'prevention': 'Maintain proper spacing, irrigation, and fertilization practices.'
},

'Squash___Powdery_mildew':{
    'name': 'Powdery Mildew in Squash',
'description': 'A fungal disease caused by Podosphaera xanthii or Erysiphe cichoracearum affecting squash plants.',
'symptoms': 'White powdery coating on leaves, stems, and sometimes fruit. Leaves may yellow and die prematurely.',
'treatment': 'Apply fungicides at first signs of infection. Remove severely infected plant parts.',
'prevention': 'Plant resistant varieties, maintain proper spacing, and ensure good air circulation.'
},

'Strawberry___Leaf_scorch':{
    'name': 'Leaf Scorch in Strawberry',
'description': 'A fungal disease caused by Diplocarpon earlianum affecting strawberry plants.',
'symptoms': 'Small, purple to reddish-purple spots on leaves that enlarge and merge, giving a scorched appearance.',
'treatment': 'Apply fungicides early in the growing season. Remove infected plant parts.',
'prevention': 'Plant resistant varieties, use drip irrigation, and maintain proper plant spacing.'
},
'Strawberry___healthy':{
    'name': 'Healthy Strawberry',
'description': 'A healthy strawberry plant showing no signs of disease.',
'symptoms': 'None - leaves are green and vibrant, stems are sturdy, and fruit development is normal.',
'treatment': 'No treatment needed.',
'prevention': 'Maintain proper spacing, irrigation, and fertilization practices.'
},

'Tomato___Bacterial_spot':{
    'name': 'Bacterial Spot in Tomato',
'description': 'A bacterial disease caused by Xanthomonas campestris pv. vesicatoria affecting tomato plants.',
'symptoms': 'Small, dark, water-soaked spots on leaves, stems, and fruit that may develop yellow halos.',
'treatment': 'Apply copper-based bactericides early in the growing season. Remove infected plant parts.',
'prevention': 'Use disease-free seeds and transplants, practice crop rotation, and avoid overhead irrigation.'
},
'Tomato___Early_blight':{
    'name': 'Early Blight in Tomato',
'description': ' A fungal disease caused by Alternaria solani affecting tomato plants.',
'symptoms': 'Dark brown concentric rings forming target-like patterns on lower leaves, eventually spreading upward.',
'treatment': 'Apply fungicides early in the growing season. Remove infected plant parts.',
'prevention': 'Plant resistant varieties, practice crop rotation, and maintain proper plant spacing.'
},
'Tomato___Late_blight':{
    'name': 'Late Blight in Tomato',
'description': 'A water mold caused by Phytophthora infestans affecting tomato plants.',
'symptoms':' Dark, water-soaked lesions on leaves and stems, white fungal growth on leaf undersides, and rotting fruit.',
'treatment': 'Apply fungicides preventively. Remove and destroy infected plant parts immediately.',
'prevention': 'Plant resistant varieties, use disease-free transplants, and avoid overhead irrigation.'
},
'Tomato___Leaf_Mold':{
    'name': 'Leaf Mold in Tomato',
'description': 'A fungal disease caused by Passalora fulva affecting tomato plants.',
'symptoms': 'Pale green to yellow spots on upper leaf surfaces with olive-green to brown fuzzy growth on leaf undersides.',
'treatment': 'Apply fungicides at first signs of infection. Improve air circulation around plants.',
'prevention': 'Maintain lower humidity levels, ensure good air circulation, and avoid overhead irrigation.'},
'Tomato___Septoria_leaf_spot':{
    'name': 'Septoria Leaf Spot in Tomato',
'description': 'A fungal disease caused by Septoria lycopersici affecting tomato plants.',
'symptoms': 'Small, circular spots with dark borders and lighter centers on lower leaves, eventually spreading upward.',
'treatment': 'Apply fungicides early in the growing season. Remove infected plant parts.',
'revention': 'Practice crop rotation, maintain proper plant spacing, and avoid overhead irrigation.'},
'Tomato___Spider_mites Two-spotted_spider_mite':{
    'name': 'Spider Mites in Tomato',
'description': 'Tiny arachnid pests (Tetranychus urticae) that feed on tomato plant tissues.',
'symptoms': 'Fine stippling or speckling on leaves, webbing on leaf undersides, and yellowing or bronzing of foliage.',
'treatment': 'Apply insecticidal soaps or miticides. Introduce predatory mites.',
'prevention': 'Maintain proper humidity levels, regularly inspect plants, and avoid drought stress.'
},
'Tomato___Target_Spot':{
    'name': 'Target Spot in Tomato',
'description': 'A fungal disease caused by Corynespora cassiicola affecting tomato plants.',
'symptoms': 'Circular dark brown spots with concentric rings on leaves, stems, and fruit.',
'treatment': 'Apply fungicides at first signs of infection. Remove infected plant parts.',
'prevention': 'Practice crop rotation, maintain proper plant spacing, and avoid overhead irrigation.'
},
'Tomato___Tomato_Yellow_Leaf_Curl_Virus':{
    'name': 'Tomato Yellow Leaf Curl Virus',
'description': 'A viral disease transmitted by whiteflies.',
'symptoms': 'Stunted growth, upward curling of leaves, yellowing of leaf margins, and reduced fruit production.',
'treatment': 'No effective treatment exists. Remove and destroy infected plants immediately.',
'prevention': 'Control whitefly vectors, use reflective mulches, and plant resistant varieties.'
},
'Tomato___Tomato_mosaic_virus':{
    'name': 'Tomato Mosaic Virus',
'description': 'A viral disease spread through infected seed, plant debris, and mechanical transmission.',
'symptoms': 'Mottled light and dark green patterns on leaves, distorted growth, and reduced fruit production.',
'treatment': 'No effective treatment exists. Remove and destroy infected plants immediately.',
'prevention': 'Use certified disease-free seeds, practice good sanitation, and avoid handling tobacco products before working with plants.'
},
'Tomato___healthy':{
    'name': 'Healthy Tomato',
'description': 'A healthy tomato plant showing no signs of disease.',
'symptoms': 'None - leaves are green and vibrant, stems are sturdy, and fruit development is normal.',
'treatment': 'No treatment needed.',
'prevention': 'Maintain proper spacing, staking, pruning, irrigation, and fertilization practices.'
}


    }
    return disease_info

# Tensorflow Model Prediction (keeping your existing function)
def model_prediction(test_image):
    model = tf.keras.models.load_model("trained_model.h5")
    image = tf.keras.preprocessing.image.load_img(test_image,target_size=(128,128))
    input_arr = tf.keras.preprocessing.image.img_to_array(image)
    input_arr = np.array([input_arr]) ##convert single img to batch
    prediction = model.predict(input_arr)
    result_index = np.argmax(prediction)
    return result_index, prediction #return index and raw prediction array

# Sidebar (keeping your existing code)
st.sidebar.title("Dashboard")
app_mode = st.sidebar.selectbox("Select Page",["Home","About","Disease Recognition"])

# Main Page (keeping your existing code)
if(app_mode=="Home"):
    # Your existing home page code
    st.header("PLANT DISEASE RECOGNITION SYSTEM")
    image_path = "home_page.jpeg"
    st.image(image_path,use_container_width=True)
    st.markdown("""
   🌿🔍 Welcome to the Plant Disease Recognition System! 🌿🔍
    
    Our mission is to help in identifying plant diseases efficiently. Upload an image of a plant, and our system will analyze it to detect any signs of diseases. Together, let's protect our crops and ensure a healthier harvest!

    ### How It Works
    1. **Upload Image:** Go to the **Disease Recognition** page and upload an image of a plant with suspected diseases.
    2. **Analysis:** Our system will process the image using advanced algorithms to identify potential diseases.
    3. **Results:** View the results and recommendations for further action.

    ### Why Choose Us?
    - **Accuracy:** Our system utilizes state-of-the-art machine learning techniques for accurate disease detection.
    - **User-Friendly:** Simple and intuitive interface for seamless user experience.
    - **Fast and Efficient:** Receive results in seconds, allowing for quick decision-making.

    ### Get Started
    Click on the **Disease Recognition** page in the sidebar to upload an image and experience the power of our Plant Disease Recognition System!

    ### About Us
    Learn more about the project, our team, and our goals on the **About** page.
    """)

# About Project (keeping your existing code)
elif(app_mode=="About"):
    # Your existing about page code
    st.header("About")
    st.markdown("""
   #### About Dataset
                This dataset is recreated using offline augmentation from the original dataset.The original dataset can be found on this github repo.
                This dataset consists of about 87K rgb images of healthy and diseased crop leaves which is categorized into 52 different classes.The total dataset is divided into 80/20 ratio of training and validation set preserving the directory structure.
                A new directory containing \ test images is created later for prediction purpose.
                #### Content
                1. train (70295 images)
                2. validation (17572 images)
    """)

# Prediction Page (modified to include disease information)
elif(app_mode=="Disease Recognition"):
    st.header("Disease Recognition")
    test_image = st.file_uploader("Choose an Image:")
    
    # Load the class names
    class_name = ['Apple___Apple_scab',
 'Apple___Black_rot',
 'Apple___Cedar_apple_rust',
 'Apple___healthy',
 'Blueberry___healthy',
 'Cherry_(including_sour)___Powdery_mildew',
 'Cherry_(including_sour)___healthy',
 'Coconut_Healthy',
 'Coconut__Caterpillars',
 'Coconut__DryingofLeaflets',
 'Coconut__Flaccidity',
 'Coconut__Leaflet',
 'Coconut__Yellowing',
 'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot',
 'Corn_(maize)___Common_rust_',
 'Corn_(maize)___Northern_Leaf_Blight',
 'Corn_(maize)___healthy',
 'Grape___Black_rot',
 'Grape___Esca_(Black_Measles)',
 'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)',
 'Grape___healthy',
 'Mango_Anthracnose',
 'Mango_Bacterial Canker',
 'Mango_Cutting Weevil',
 'Mango_Die Back',
 'Mango_Gall Midge',
 'Mango_Healthy',
 'Mango_Powdery Mildew',
 'Mango_Sooty Mould',
 'Orange___Haunglongbing_(Citrus_greening)',
 'Peach___Bacterial_spot',
 'Peach___healthy',
 'Pepper,_bell___Bacterial_spot',
 'Pepper,_bell___healthy',
 'Potato___Early_blight',
 'Potato___Late_blight',
 'Potato___healthy',
 'Raspberry___healthy',
 'Soybean___healthy',
 'Squash___Powdery_mildew',
 'Strawberry___Leaf_scorch',
 'Strawberry___healthy',
 'Tomato___Bacterial_spot',
 'Tomato___Early_blight',
 'Tomato___Late_blight',
 'Tomato___Leaf_Mold',
 'Tomato___Septoria_leaf_spot',
 'Tomato___Spider_mites Two-spotted_spider_mite',
 'Tomato___Target_Spot',
 'Tomato___Tomato_Yellow_Leaf_Curl_Virus',
 'Tomato___Tomato_mosaic_virus',
 'Tomato___healthy']
    
    if(st.button("Show Image")):
        st.image(test_image,width=4,use_column_width=True)
    
    # Predict button
    if(st.button("Predict")):
        if test_image is not None:
            with st.spinner("Analyzing image..."):
                # Get prediction
                result_index, raw_prediction = model_prediction(test_image)
                predicted_class = class_name[result_index]
                confidence = float(raw_prediction[0][result_index]) * 100
                
                # Display prediction result
                st.success(f"Prediction: {predicted_class.replace('___', ' - ')}")
                st.info(f"Confidence: {confidence:.2f}%")
                
                # Load and display disease information
                disease_info = load_disease_info()
                
                # Display disease information if available
                if predicted_class in disease_info:
                    info = disease_info[predicted_class]
                    
                    # Create tabs for organized information display
                    tab1, tab2, tab3, tab4 = st.tabs(["Description", "Symptoms", "Treatment", "Prevention"])
                    
                    with tab1:
                        st.subheader(info['name'])
                        st.write(info['description'])
                    
                    with tab2:
                        st.subheader("Symptoms")
                        st.write(info['symptoms'])
                    
                    with tab3:
                        st.subheader("Treatment")
                        st.write(info['treatment'])
                    
                    with tab4:
                        st.subheader("Prevention")
                        st.write(info['prevention'])
                    
                    # Add a section for similar diseases with their confidence scores
                    st.subheader("Other Possibilities")
                    
                    # Create a dataframe for top 3 predictions (excluding the top one)
                    top_indices = np.argsort(raw_prediction[0])[-4:-1][::-1]  # Get indices of top 2-4 predictions
                    similar_diseases = []
                    
                    for idx in top_indices:
                        disease_name = class_name[idx].replace('___', ' - ')
                        prob = float(raw_prediction[0][idx]) * 100
                        similar_diseases.append({"Disease": disease_name, "Probability": f"{prob:.2f}%"})
                    
                    if similar_diseases:
                        st.table(pd.DataFrame(similar_diseases))
                else:
                    if "healthy" in predicted_class.lower():
                        st.success("Good news! The plant appears to be healthy.")
                    else:
                        st.warning("Detailed information for this disease is not available in our database.")
        else:
            st.error("Please upload an image first")
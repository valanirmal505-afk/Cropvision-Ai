
document.addEventListener("DOMContentLoaded", () => {
    const STORAGE_KEY = "cropvision-language";

    const translations = {
        en: {
            // Navigation
            language: "Language",
            home: "Home",
            scanner: "AI Scanner",
            market: "Solutions",
            solutions: "Solutions",
            weather: "Weather",
            contact: "Contact",
            history: "History",
            chatbot: "AI Assistant",
            navOverview: "Overview",
            navScanner: "AI Scanner",
            navSolutions: "Solutions",
            navContact: "Contact",
            navLaunch: "Launch AI",

            // Home page - Hero
            heroEyebrow: "SMART AGRICULTURE TECHNOLOGY",
            homeTitleFirst: "Protect Your",
            homeTitleSecond: "Crops With AI",
            heroDescription: "Discover a smarter way to identify plant diseases. Upload a leaf image and let CropVision AI help you understand possible plant health problems.",
            heroStart: "Start Scanning",
            heroExplore: "Explore Platform",
            heroPowered: "POWERED BY ARTIFICIAL INTELLIGENCE",

            // Home page - Overview
            overviewEyebrow: "ABOUT THE PROJECT",
            overviewTitle: "Bringing AI Into Agriculture",
            projectTitle: "CropVision AI Platform",
            overviewDescription: "CropVision AI combines artificial intelligence and agriculture to help users identify possible plant diseases through leaf image analysis.",
            projectDescription: "An AI-powered plant disease detection platform designed to make plant health analysis more accessible and understandable.",

            // Home page - Capabilities
            capabilityTitle: "PLATFORM CAPABILITIES",
            capabilityHeading: "Intelligent Tools For Plant Health",
            capabilityDescription: "Explore the features that make CropVision AI useful for understanding plant health.",
            featureDetection: "AI Disease Detection",
            featureDetectionDescription: "Analyse plant leaf images using a trained deep learning model to identify possible diseases.",
            featureInsights: "Plant Health Insights",
            featureInsightsDescription: "View disease information and understand the predicted condition of your plant.",
            featureSolutions: "Suggested Solutions",
            featureSolutionsDescription: "Explore prevention information and relevant agricultural resources.",

            // Home page - Workflow
            workflowEyebrow: "SIMPLE WORKFLOW",
            workflowTitle: "How CropVision Works",
            workflowDescription: "Get started with plant disease analysis in three simple steps.",
            stepOneTitle: "Upload Leaf Image",
            stepOneDescription: "Choose an existing plant leaf image or capture a new one using your camera.",
            stepTwoTitle: "AI Analysis",
            stepTwoDescription: "The trained AI model analyses the image and predicts a possible disease class.",
            stepThreeTitle: "View Results",
            stepThreeDescription: "Explore the prediction, disease details, prevention information and resources.",

            // Home page - Technology
            technologyEyebrow: "OUR TECHNOLOGY",
            technologyTitle: "Built With AI Technology",
            technologyDescription: "CropVision AI uses machine learning, computer vision and deep learning technologies for plant image analysis.",

            // Home page - CTA and footer
            ctaEyebrow: "START YOUR JOURNEY",
            ctaTitle: "Give Your Crops Smarter Care",
            ctaDescription: "Start exploring CropVision AI and discover how artificial intelligence can support plant health analysis.",
            ctaButton: "Open AI Scanner",
            footerDescription: "Smart technology for healthier agriculture.",
            footerCopyright: "© 2026 CropVision AI. All rights reserved.",

            // Scanner
            scannerTitle: "AI Crop Disease Scanner",
            scannerSubtitle: "Upload a leaf image and let AI analyze it.",
            scannerDescription: "Upload or capture a crop leaf image to analyze its possible health condition using artificial intelligence.",
            selectCrop: "Select Crop",
            chooseCrop: "Choose your crop",
            uploadImage: "Upload Leaf Image",
            openCamera: "Open Camera",
            capturePhoto: "Capture Photo",
            chooseImage: "Choose Image",
            analyze: "Analyze with AI",
            analyzeImage: "ANALYZE IMAGE WITH AI",
            analyzing: "Analyzing...",
            preview: "Image Preview",
            retake: "Retake Photo",
            dropImage: "Place Your Leaf Image Here",
            supportedFormats: "JPG, JPEG, PNG or WEBP · Maximum 10 MB",
            closeCamera: "Close Camera",
            importantNote: "IMPORTANT NOTE",
            scannerDisclaimer: "AI predictions are for informational purposes and should be verified by an agricultural expert.",
            selectedFile: "SELECTED FILE:",
            systemOnline: "SYSTEM ONLINE",
            diagnosticInterface: "DIAGNOSTIC INTERFACE",
            scanHint: "Upload a clear image of a crop leaf to begin analysis.",
            imageReady: "IMAGE READY",
            liveCamera: "LIVE CAMERA",

            // Common messages
            loading: "Please wait...",
            selectImageError: "Please select a leaf image first.",
            selectCropError: "Please select a crop.",
            cameraError: "Camera access is unavailable. Please use image upload.",
            invalidImage: "Please select a valid JPG, PNG or WEBP image.",
            imageTooLarge: "Image size must be less than 10 MB.",
            cameraPermission: "Camera permission was denied. Please allow camera access or upload an image.",
            analysisError: "Something went wrong during analysis. Please try again.",

            // Results
            resultTitle: "AI Analysis Result",
            topPrediction: "Top Prediction",
            confidence: "Model Confidence",
            otherPredictions: "Other Predictions",
            advisory: "Agricultural Advisory",
            recommendations: "Recommendations",
            disclaimer: "AI predictions are screening assistance, not a confirmed plant disease diagnosis.",
            uploadedImage: "Uploaded Image",
            newScan: "Start New Scan",
            analysisComplete: "NEURAL ANALYSIS // COMPLETED",
            diagnosisTitle: "AI Diagnosis Report",
            diagnosisDescription: "Your crop image has been analyzed by CropVision AI.",
            detectedCondition: "ANALYZED LEAF IMAGE",
            uploadedImageError: "Uploaded image could not be loaded.",
            uploadedImageUnavailable: "Uploaded image is unavailable.",
            originalImageCaption: "Original image submitted for AI analysis.",
            predictedClass: "AI DETECTED CONDITION",
            modelOutput: "MODEL OUTPUT:",
            predictionCaption: "This is the prediction generated by the trained CNN model.",
            diseaseReference: "DISEASE REFERENCE",
            diseaseInformation: "Disease Information",
            noReferenceImage: "No reference image available.",
            preventionCare: "CROP CARE GUIDANCE",
            preventionSteps: "Prevention & Care",
            suggestedSolution: "RECOMMENDED RESOURCE",
            recommendedProduct: "Suggested Product",
            productDescription: "Suggested agricultural resource for further information.",
            solutionImageError: "Solution image could not be loaded.",
            noSolutionImage: "No solution image available.",
            viewProduct: "VIEW RESOURCE ↗",
            resultDisclaimer: "CropVision AI provides an AI-generated prediction for educational and informational purposes. Results may not always be accurate. Verify the condition with a qualified agricultural expert before making treatment decisions.",
            analyzeAnother: "ANALYZE ANOTHER IMAGE",
            homeButton: "BACK TO HOME",
            reportHeading: "AI Diagnosis",
            reportHighlight: "Report",
            reportSubtitle: "CropVision AI 3.0 · Intelligent Crop Analysis",
            analysisCompleted: "NEURAL ANALYSIS // COMPLETED",
            modelConfidence: "Model Confidence",
            cropMismatch: "Crop Mismatch Detected",
            cropMismatchMessage: "The selected crop does not match the crop detected in your uploaded image.",
            selectedCrop: "Selected Crop:",
            detectedCrop: "Detected Crop:",
            detectionConfidence: "Detection Confidence:",
            mismatchInstruction: "Please select the correct crop and upload a clear image of its leaf.",
            backHome: "Back to Home",
            tryAgain: "Try Again",

            // Weather
            weatherTitle: "Live Weather",

            // Chatbot
            chatbotTitle: "CropVision AI Assistant",
            chatbotPlaceholder: "Ask a farming question...",
            send: "Send",
            welcome: "Welcome to CropVision AI"
        },

        gu: {
            // Navigation
            language: "ભાષા",
            home: "હોમ",
            scanner: "AI સ્કેનર",
            market: "ઉકેલો",
            solutions: "ઉકેલો",
            weather: "હવામાન",
            contact: "સંપર્ક",
            history: "ઇતિહાસ",
            chatbot: "AI સહાયક",
            navOverview: "ઝાંખી",
            navScanner: "AI સ્કેનર",
            navSolutions: "ઉકેલો",
            navContact: "સંપર્ક",
            navLaunch: "AI શરૂ કરો",

            // Home page - Hero
            heroEyebrow: "સ્માર્ટ કૃષિ ટેકનોલોજી",
            homeTitleFirst: "તમારા પાકને સુરક્ષિત રાખો",
            homeTitleSecond: "AI સાથે",
            heroDescription: "છોડના રોગોને ઓળખવાની વધુ સ્માર્ટ રીત શોધો. પાનની છબી અપલોડ કરો અને CropVision AI દ્વારા છોડના સ્વાસ્થ્યની સંભવિત સમસ્યાઓ સમજો.",
            heroStart: "સ્કેનિંગ શરૂ કરો",
            heroExplore: "પ્લેટફોર્મ જુઓ",
            heroPowered: "આર્ટિફિશિયલ ઇન્ટેલિજન્સ દ્વારા સંચાલિત",

            // Home page - Overview
            overviewEyebrow: "પ્રોજેક્ટ વિશે",
            overviewTitle: "કૃષિમાં AI નો ઉપયોગ",
            projectTitle: "CropVision AI પ્લેટફોર્મ",
            overviewDescription: "CropVision AI આર્ટિફિશિયલ ઇન્ટેલિજન્સ અને કૃષિને જોડીને પાનની છબીના વિશ્લેષણ દ્વારા છોડના સંભવિત રોગો ઓળખવામાં મદદ કરે છે.",
            projectDescription: "છોડના સ્વાસ્થ્યનું વિશ્લેષણ સરળ અને સમજવા યોગ્ય બનાવવા માટે બનાવેલું AI આધારિત રોગ શોધ પ્લેટફોર્મ.",

            // Home page - Capabilities
            capabilityTitle: "પ્લેટફોર્મની સુવિધાઓ",
            capabilityHeading: "છોડના સ્વાસ્થ્ય માટે સ્માર્ટ સાધનો",
            capabilityDescription: "છોડના સ્વાસ્થ્યને સમજવામાં મદદરૂપ CropVision AI ની સુવિધાઓ જાણો.",
            featureDetection: "AI દ્વારા રોગની ઓળખ",
            featureDetectionDescription: "સંભવિત રોગો ઓળખવા માટે પ્રશિક્ષિત ડીપ લર્નિંગ મોડેલથી પાનની છબીઓનું વિશ્લેષણ કરો.",
            featureInsights: "છોડના સ્વાસ્થ્યની માહિતી",
            featureInsightsDescription: "રોગ વિશેની માહિતી જુઓ અને તમારા છોડની સંભવિત સ્થિતિ સમજો.",
            featureSolutions: "સૂચવેલા ઉકેલો",
            featureSolutionsDescription: "રોગ નિવારણની માહિતી અને સંબંધિત કૃષિ સંસાધનો જાણો.",

            // Home page - Workflow
            workflowEyebrow: "સરળ પ્રક્રિયા",
            workflowTitle: "CropVision કેવી રીતે કાર્ય કરે છે",
            workflowDescription: "ત્રણ સરળ પગલાંમાં છોડના રોગનું વિશ્લેષણ શરૂ કરો.",
            stepOneTitle: "પાનની છબી અપલોડ કરો",
            stepOneDescription: "છોડના પાનની છબી પસંદ કરો અથવા કેમેરાથી નવી છબી લો.",
            stepTwoTitle: "AI વિશ્લેષણ",
            stepTwoDescription: "પ્રશિક્ષિત AI મોડેલ છબીનું વિશ્લેષણ કરીને સંભવિત રોગની ઓળખ કરે છે.",
            stepThreeTitle: "પરિણામ જુઓ",
            stepThreeDescription: "અનુમાન, રોગની વિગતો, નિવારણની માહિતી અને સંસાધનો જુઓ.",

            // Home page - Technology
            technologyEyebrow: "અમારી ટેકનોલોજી",
            technologyTitle: "AI ટેકનોલોજીથી બનાવેલું",
            technologyDescription: "CropVision AI છોડની છબીઓનું વિશ્લેષણ કરવા માટે મશીન લર્નિંગ, કમ્પ્યુટર વિઝન અને ડીપ લર્નિંગ ટેકનોલોજીનો ઉપયોગ કરે છે.",

            // Home page - CTA and footer
            ctaEyebrow: "તમારી સફર શરૂ કરો",
            ctaTitle: "તમારા પાકની વધુ સ્માર્ટ રીતે સંભાળ રાખો",
            ctaDescription: "CropVision AI નો ઉપયોગ શરૂ કરો અને જાણો કે આર્ટિફિશિયલ ઇન્ટેલિજન્સ છોડના સ્વાસ્થ્યના વિશ્લેષણમાં કેવી રીતે મદદ કરી શકે છે.",
            ctaButton: "AI સ્કેનર ખોલો",
            footerDescription: "સ્વસ્થ કૃષિ માટે સ્માર્ટ ટેકનોલોજી.",
            footerCopyright: "© 2026 CropVision AI. સર્વાધિકાર સુરક્ષિત.",

            // Scanner
            scannerTitle: "AI પાક રોગ સ્કેનર",
            scannerSubtitle: "પાંદડાનો ફોટો અપલોડ કરો અને AI દ્વારા તપાસો.",
            scannerDescription: "કૃત્રિમ બુદ્ધિમત્તા દ્વારા પાકના સ્વાસ્થ્યનું વિશ્લેષણ કરવા માટે પાનનો ફોટો અપલોડ કરો અથવા કેમેરાથી લો.",
            selectCrop: "પાક પસંદ કરો",
            chooseCrop: "તમારો પાક પસંદ કરો",
            uploadImage: "પાંદડાનો ફોટો અપલોડ કરો",
            openCamera: "કેમેરા ખોલો",
            capturePhoto: "ફોટો લો",
            chooseImage: "ફોટો પસંદ કરો",
            analyze: "AI દ્વારા તપાસો",
            analyzeImage: "AI દ્વારા ફોટાનું વિશ્લેષણ કરો",
            analyzing: "તપાસ ચાલુ છે...",
            preview: "ફોટો પ્રીવ્યૂ",
            retake: "ફરીથી ફોટો લો",
            dropImage: "તમારા પાનનો ફોટો અહીં મૂકો",
            supportedFormats: "JPG, JPEG, PNG અથવા WEBP · મહત્તમ 10 MB",
            closeCamera: "કેમેરા બંધ કરો",
            importantNote: "મહત્વપૂર્ણ નોંધ",
            scannerDisclaimer: "AI દ્વારા મળેલું અનુમાન માત્ર માહિતી માટે છે. કૃષિ નિષ્ણાત પાસે તેની ખાતરી કરાવો.",
            selectedFile: "પસંદ કરેલી ફાઇલ:",
            systemOnline: "સિસ્ટમ કાર્યરત છે",
            diagnosticInterface: "તપાસ ઇન્ટરફેસ",
            scanHint: "વિશ્લેષણ શરૂ કરવા માટે પાકના પાનનો સ્પષ્ટ ફોટો અપલોડ કરો.",
            imageReady: "ફોટો તૈયાર છે",
            liveCamera: "લાઇવ કેમેરા",

            // Common messages
            loading: "કૃપા કરીને રાહ જુઓ...",
            selectImageError: "કૃપા કરીને પહેલાં પાંદડાનો ફોટો પસંદ કરો.",
            selectCropError: "કૃપા કરીને પાક પસંદ કરો.",
            cameraError: "કેમેરા ઉપલબ્ધ નથી. કૃપા કરીને ફોટો અપલોડ કરો.",
            invalidImage: "કૃપા કરીને JPG, PNG અથવા WEBP ફોટો પસંદ કરો.",
            imageTooLarge: "ફોટાનું કદ 10 MB કરતાં ઓછું હોવું જોઈએ.",
            cameraPermission: "કેમેરાની પરવાનગી મળી નથી. કેમેરાની પરવાનગી આપો અથવા ફોટો અપલોડ કરો.",
            analysisError: "વિશ્લેષણ દરમિયાન સમસ્યા આવી. કૃપા કરીને ફરી પ્રયાસ કરો.",

            // Results
            resultTitle: "AI તપાસનું પરિણામ",
            topPrediction: "મુખ્ય અનુમાન",
            confidence: "મોડેલનો વિશ્વાસ સ્કોર",
            otherPredictions: "અન્ય અનુમાનો",
            advisory: "કૃષિ માર્ગદર્શન",
            recommendations: "ભલામણો",
            disclaimer: "AI પરિણામ માત્ર પ્રાથમિક માર્ગદર્શન છે, રોગનું અંતિમ નિદાન નથી.",
            uploadedImage: "અપલોડ કરેલો ફોટો",
            newScan: "નવી તપાસ શરૂ કરો",
            analysisComplete: "AI વિશ્લેષણ // પૂર્ણ થયું",
            diagnosisTitle: "AI રોગ નિદાન રિપોર્ટ",
            diagnosisDescription: "તમારા પાકના ફોટાનું CropVision AI દ્વારા વિશ્લેષણ કરવામાં આવ્યું છે.",
            detectedCondition: "વિશ્લેષણ કરેલો પાંદડાનો ફોટો",
            uploadedImageError: "અપલોડ કરેલો ફોટો લોડ થઈ શક્યો નથી.",
            uploadedImageUnavailable: "અપલોડ કરેલો ફોટો ઉપલબ્ધ નથી.",
            originalImageCaption: "AI વિશ્લેષણ માટે મોકલેલો મૂળ ફોટો.",
            predictedClass: "AI દ્વારા ઓળખાયેલી સ્થિતિ",
            modelOutput: "મોડેલનું પરિણામ:",
            predictionCaption: "આ તાલીમ પામેલા CNN મોડેલ દ્વારા આપવામાં આવેલ અનુમાન છે.",
            diseaseReference: "રોગ સંદર્ભ",
            diseaseInformation: "રોગ વિશેની માહિતી",
            noReferenceImage: "સંદર્ભ માટે કોઈ ફોટો ઉપલબ્ધ નથી.",
            preventionCare: "પાકની સંભાળ માટે માર્ગદર્શન",
            preventionSteps: "રોગથી બચાવ અને સંભાળ",
            suggestedSolution: "ભલામણ કરેલ સાધન",
            recommendedProduct: "સૂચવેલ ઉત્પાદન",
            productDescription: "વધુ માહિતી માટે સૂચવેલ કૃષિ સાધન.",
            solutionImageError: "ઉકેલનો ફોટો લોડ થઈ શક્યો નથી.",
            noSolutionImage: "ઉકેલનો કોઈ ફોટો ઉપલબ્ધ નથી.",
            viewProduct: "વધુ માહિતી જુઓ ↗",
            resultDisclaimer: "CropVision AI શૈક્ષણિક અને માહિતીના હેતુ માટે AI આધારિત અનુમાન આપે છે. પરિણામ હંમેશા સચોટ ન પણ હોય. સારવારનો નિર્ણય લેતા પહેલાં યોગ્ય કૃષિ નિષ્ણાત પાસે રોગની ખાતરી કરાવો.",
            analyzeAnother: "બીજા ફોટાનું વિશ્લેષણ કરો",
            homeButton: "હોમ પેજ પર પાછા જાઓ",
            reportHeading: "AI રોગ નિદાન",
            reportHighlight: "રિપોર્ટ",
            reportSubtitle: "CropVision AI 3.0 · બુદ્ધિશાળી પાક વિશ્લેષણ",
            analysisCompleted: "AI વિશ્લેષણ // પૂર્ણ થયું",
            modelConfidence: "મોડેલનો વિશ્વાસ સ્કોર",
            cropMismatch: "પાક મેળ ખાતો નથી",
            cropMismatchMessage: "પસંદ કરેલો પાક તમારા અપલોડ કરેલા ફોટામાં ઓળખાયેલા પાક સાથે મેળ ખાતો નથી.",
            selectedCrop: "પસંદ કરેલો પાક:",
            detectedCrop: "ઓળખાયેલો પાક:",
            detectionConfidence: "ઓળખવાની વિશ્વસનીયતા:",
            mismatchInstruction: "કૃપા કરીને સાચો પાક પસંદ કરો અને તેના પાનનો સ્પષ્ટ ફોટો અપલોડ કરો.",
            backHome: "હોમ પેજ પર પાછા જાઓ",
            tryAgain: "ફરી પ્રયાસ કરો",

            // Weather
            weatherTitle: "લાઇવ હવામાન",

            // Chatbot
            chatbotTitle: "CropVision AI સહાયક",
            chatbotPlaceholder: "ખેતી વિશે તમારો પ્રશ્ન પૂછો...",
            send: "મોકલો",
            welcome: "CropVision AI માં આપનું સ્વાગત છે"
        }
    };

    // Gujarati crop names. Keys use underscores.
    const cropTranslations = {
        apple: "સફરજન",
        ash_gourd: "પેઠા",
        banana: "કેળું",
        bean: "વાલ",
        bell_pepper: "શિમલા મરચાં",
        betel: "નાગરવેલ",
        bitter_gourd: "કારેલા",
        black_gram: "અડદ",
        blueberry: "બ્લૂબેરી",
        bottle_gourd: "દૂધી",
        brinjal_eggplant: "રીંગણ",
        cabbage: "કોબીજ",
        cashew: "કાજુ",
        cauliflower: "ફૂલકોબી",
        cherry: "ચેરી",
        chilli: "મરચાં",
        citrus_orange: "સંતરાં",
        coconut: "નાળિયેર",
        coffee: "કોફી",
        corn_maize: "મકાઈ",
        cotton: "કપાસ",
        cowpea: "ચોળી",
        cucumber: "કાકડી",
        custard_apple: "સીતાફળ",
        finger_millet_ragi: "નાગલી (રાગી)",
        garlic: "લસણ",
        ginger: "આદુ",
        grape: "દ્રાક્ષ",
        groundnut: "મગફળી",
        guava: "જામફળ",
        jamun: "જાંબુ",
        jute: "શણ",
        lemon: "લીંબુ",
        lentil: "મસૂર",
        malabar_spinach: "વેલની ભાજી",
        mango: "કેરી",
        moringa: "સરગવો",
        okra: "ભીંડો",
        onion: "ડુંગળી",
        papaya: "પપૈયું",
        peach: "આલૂ",
        pomegranate: "દાડમ",
        potato: "બટાકા",
        pumpkin: "કોળું",
        radish: "મૂળો",
        raspberry: "રાસબેરી",
        rice: "ડાંગર",
        soybean: "સોયાબીન",
        spinach: "પાલક",
        squash: "સ્ક્વોશ",
        strawberry: "સ્ટ્રોબેરી",
        sugarcane: "શેરડી",
        sunflower: "સૂર્યમુખી",
        tea: "ચા",
        tobacco: "તમાકુ",
        tomato: "ટામેટાં",
        turmeric: "હળદર",
        watermelon: "તરબૂચ",
        wheat: "ઘઉં"
    };

    function getLanguage() {
        try {
            return localStorage.getItem(STORAGE_KEY) === "gu" ? "gu" : "en";
        } catch (error) {
            return "en";
        }
    }

    // Normalize crop identifiers to match dictionary keys.
    function normalizeCropName(name) {
        return String(name)
            .trim()
            .toLowerCase()
            .replace(/[\s-]+/g, "_")
            .replace(/_+/g, "_");
    }

    function translateCropDropdown(language) {
        const cropSelect = document.getElementById("cropSelect");
        if (!cropSelect) return;

        Array.from(cropSelect.options).forEach(option => {
            if (!option.value) return;

            const key = normalizeCropName(option.value);

            const englishName = option.value
                .replace(/[_-]+/g, " ")
                .replace(/\s+/g, " ")
                .trim()
                .replace(/\b\w/g, letter => letter.toUpperCase());

            option.textContent = language === "gu"
                ? (cropTranslations[key] || englishName)
                : englishName;
        });
    }

    function updateLanguage(language) {
        const selectedLanguage = language === "gu" ? "gu" : "en";
        const dictionary = translations[selectedLanguage];

        try {
            localStorage.setItem(STORAGE_KEY, selectedLanguage);
        } catch (error) {
            console.warn("Could not save language preference.");
        }

        document.documentElement.lang = selectedLanguage;

        // Translate normal text.
        document.querySelectorAll("[data-i18n]").forEach(element => {
            const key = element.dataset.i18n;

            if (Object.prototype.hasOwnProperty.call(dictionary, key)) {
                element.textContent = dictionary[key];
            }
        });

        // Translate elements with separate English and Gujarati values.
        document.querySelectorAll("[data-lang-en][data-lang-gu]").forEach(element => {
            element.textContent = selectedLanguage === "gu"
                ? element.dataset.langGu
                : element.dataset.langEn;
        });

        // Translate placeholders.
        document.querySelectorAll("[data-i18n-placeholder]").forEach(element => {
            const key = element.dataset.i18nPlaceholder;

            if (dictionary[key] !== undefined) {
                element.placeholder = dictionary[key];
            }
        });

        // Translate title attributes.
        document.querySelectorAll("[data-i18n-title]").forEach(element => {
            const key = element.dataset.i18nTitle;

            if (dictionary[key] !== undefined) {
                element.title = dictionary[key];
            }
        });

        // Translate crop dropdown.
        translateCropDropdown(selectedLanguage);

        // Update language buttons.
        document.querySelectorAll("[data-language]").forEach(button => {
            const active = button.dataset.language === selectedLanguage;

            button.classList.toggle("active", active);
            button.setAttribute("aria-pressed", String(active));
        });

        // Update hidden form inputs.
        document.querySelectorAll('input[name="lang"]').forEach(input => {
            input.value = selectedLanguage;
        });

        // Update language selectors.
        document.querySelectorAll("[data-language-select]").forEach(select => {
            select.value = selectedLanguage;
        });

        // Notify other scripts.
        document.dispatchEvent(
            new CustomEvent("cropvision-language-changed", {
                detail: { language: selectedLanguage }
            })
        );
    }

    // Language button events.
    document.querySelectorAll("[data-language]").forEach(button => {
        button.addEventListener("click", () => {
            updateLanguage(button.dataset.language);
        });
    });

    // Dropdown language events.
    document.querySelectorAll("[data-language-select]").forEach(select => {
        select.addEventListener("change", () => {
            updateLanguage(select.value);
        });
    });

    // Apply saved language.
    updateLanguage(getLanguage());

    // Global language function.
    window.setCropVisionLanguage = updateLanguage;
});

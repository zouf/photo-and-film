import os

def generate_fuji_vibrant_preset(filename="fuji_vibrant.xmp"):
    """
    Generates a Lightroom preset in .xmp format for a vibrant Fuji film look.
    """
    xmp_content = """<x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 5.6-c140 79.160451, 2017/05/06-01:08:21        ">
   <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
      <rdf:Description rdf:about=""
            xmlns:crs="http://ns.adobe.com/camera-raw-settings/1.0/"
            crs:PresetType="Normal"
            crs:Cluster=""
            crs:UUID="E8B1A0B6-3736-43C3-9A8D-3E5A5A9E6B94"
            crs:SupportsAmount="False"
            crs:SupportsColor="True"
            crs:SupportsMonochrome="True"
            crs:SupportsHighDynamicRange="True"
            crs:SupportsNormalDynamicRange="True"
            crs:SupportsSceneReferred="True"
            crs:SupportsOutputReferred="True"
            crs:CameraModelRestriction=""
            crs:CameraSerialNumberRestriction=""
            crs:LensProfileEnable="0"
            crs:LensProfileSetup="0"
            crs:LensProfileFilename=""
            crs:LensProfileName=""
            crs:LensProfileAutomated="False"
            crs:LensProfileDistortionScale="100"
            crs:LensProfileVignettingScale="100"
            crs:HasSettings="True"
            crs:HasCrop="False"
            crs:AlreadyApplied="False"
            crs:ToneCurveName="Medium Contrast"
            crs:ToneCurveName2012="Linear"
            crs:LookName=""
            crs:LookAmount="1"
            crs:Saturation="+20"
            crs:Vibrance="+15"
            crs:ShadowTint="0"
            crs:RedHue="0"
            crs:RedSaturation="0"
            crs:GreenHue="0"
            crs:GreenSaturation="+5"
            crs:BlueHue="0"
            crs:BlueSaturation="+10"
            crs:SplitToningShadowHue="0"
            crs:SplitToningShadowSaturation="0"
            crs:SplitToningHighlightHue="0"
            crs:SplitToningHighlightSaturation="0"
            crs:SplitToningBalance="0"
            crs:ParametricShadows="0"
            crs:ParametricDarks="0"
            crs:ParametricLights="0"
            crs:ParametricHighlights="0"
            crs:ParametricShadowSplit="25"
            crs:ParametricMidtoneSplit="50"
            crs:ParametricHighlightSplit="75"
            crs:Sharpening="40"
            crs:SharpenRadius="+1.0"
            crs:SharpenDetail="25"
            crs:SharpenEdgeMasking="0"
            crs:LuminanceSmoothing="0"
            crs:ColorNoiseReduction="25"
            crs:GrainAmount="20"
            crs:GrainSize="25"
            crs:GrainFrequency="50"
            crs:PostCropVignetteAmount="0"
            crs:ConvertToGrayscale="False"
            crs:Version="13.1">
         <crs:ToneCurvePV2012>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>32, 22</rdf:li>
               <rdf:li>64, 56</rdf:li>
               <rdf:li>128, 128</rdf:li>
               <rdf:li>192, 196</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012>
         <crs:ToneCurvePV2012Red>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Red>
         <crs:ToneCurvePV2012Green>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Green>
         <crs:ToneCurvePV2012Blue>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Blue>
      </rdf:Description>
   </rdf:RDF>
</x:xmpmeta>
"""
    with open(os.path.join("fuji-vibrant", filename), "w") as f:
        f.write(xmp_content)

def generate_kodak_gold_400_preset(filename="kodak_gold_400.xmp"):
    """
    Generates a Lightroom preset in .xmp format for a Kodak Gold 400 film look.
    """
    xmp_content = """<x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 5.6-c140 79.160451, 2017/05/06-01:08:21        ">
   <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
      <rdf:Description rdf:about=""
            xmlns:crs="http://ns.adobe.com/camera-raw-settings/1.0/"
            crs:PresetType="Normal"
            crs:Cluster=""
            crs:UUID="C6B4AD6B-3E72-4689-989B-2E6A5A3D4E4F"
            crs:SupportsAmount="False"
            crs:SupportsColor="True"
            crs:SupportsMonochrome="True"
            crs:SupportsHighDynamicRange="True"
            crs:SupportsNormalDynamicRange="True"
            crs:SupportsSceneReferred="True"
            crs:SupportsOutputReferred="True"
            crs:CameraModelRestriction=""
            crs:CameraSerialNumberRestriction=""
            crs:LensProfileEnable="0"
            crs:LensProfileSetup="0"
            crs:LensProfileFilename=""
            crs:LensProfileName=""
            crs:LensProfileAutomated="False"
            crs:LensProfileDistortionScale="100"
            crs:LensProfileVignettingScale="100"
            crs:HasSettings="True"
            crs:HasCrop="False"
            crs:AlreadyApplied="False"
            crs:ToneCurveName="Linear"
            crs:ToneCurveName2012="Linear"
            crs:LookName=""
            crs:LookAmount="1"
            crs:Saturation="-10"
            crs:Vibrance="+5"
            crs:ShadowTint="+10"
            crs:RedHue="+4"
            crs:RedSaturation="-5"
            crs:GreenHue="-6"
            crs:GreenSaturation="-8"
            crs:BlueHue="+2"
            crs:BlueSaturation="-10"
            crs:SplitToningShadowHue="40"
            crs:SplitToningShadowSaturation="10"
            crs:SplitToningHighlightHue="40"
            crs:SplitToningHighlightSaturation="5"
            crs:SplitToningBalance="+20"
            crs:ParametricShadows="0"
            crs:ParametricDarks="0"
            crs:ParametricLights="0"
            crs:ParametricHighlights="0"
            crs:ParametricShadowSplit="25"
            crs:ParametricMidtoneSplit="50"
            crs:ParametricHighlightSplit="75"
            crs:Sharpening="25"
            crs:SharpenRadius="+1.0"
            crs:SharpenDetail="25"
            crs:SharpenEdgeMasking="0"
            crs:LuminanceSmoothing="10"
            crs:ColorNoiseReduction="25"
            crs:GrainAmount="30"
            crs:GrainSize="35"
            crs:GrainFrequency="50"
            crs:PostCropVignetteAmount="-10"
            crs:ConvertToGrayscale="False"
            crs:Version="13.1">
         <crs:ToneCurvePV2012>
            <rdf:Seq>
               <rdf:li>0, 10</rdf:li>
               <rdf:li>64, 68</rdf:li>
               <rdf:li>128, 130</rdf:li>
               <rdf:li>192, 194</rdf:li>
               <rdf:li>255, 245</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012>
         <crs:ToneCurvePV2012Red>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Red>
         <crs:ToneCurvePV2012Green>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </Seq>
         </crs:ToneCurvePV2012Green>
         <crs:ToneCurvePV2012Blue>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Blue>
      </rdf:Description>
   </rdf:RDF>
</x:xmpmeta>
"""
    with open(os.path.join("kodak-400", filename), "w") as f:
        f.write(xmp_content)

def generate_chrome_classic_preset(filename="chrome_classic.xmp"):
    """
    Generates a Lightroom preset in .xmp format for a classic chrome film look.
    """
    xmp_content = """<x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 5.6-c140 79.160451, 2017/05/06-01:08:21        ">
   <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
      <rdf:Description rdf:about=""
            xmlns:crs="http://ns.adobe.com/camera-raw-settings/1.0/"
            crs:PresetType="Normal"
            crs:Cluster=""
            crs:UUID="A8B8B3E1-3E3E-4E4E-8E8E-3E5A5A9E6B94"
            crs:SupportsAmount="False"
            crs:SupportsColor="True"
            crs:SupportsMonochrome="True"
            crs:SupportsHighDynamicRange="True"
            crs:SupportsNormalDynamicRange="True"
            crs:SupportsSceneReferred="True"
            crs:SupportsOutputReferred="True"
            crs:CameraModelRestriction=""
            crs:CameraSerialNumberRestriction=""
            crs:LensProfileEnable="0"
            crs:LensProfileSetup="0"
            crs:LensProfileFilename=""
            crs:LensProfileName=""
            crs:LensProfileAutomated="False"
            crs:LensProfileDistortionScale="100"
            crs:LensProfileVignettingScale="100"
            crs:HasSettings="True"
            crs:HasCrop="False"
            crs:AlreadyApplied="False"
            crs:ToneCurveName="Linear"
            crs:ToneCurveName2012="Linear"
            crs:LookName=""
            crs:LookAmount="1"
            crs:Saturation="-25"
            crs:Vibrance="-5"
            crs:ShadowTint="-10"
            crs:RedHue="0"
            crs:RedSaturation="-10"
            crs:GreenHue="-5"
            crs:GreenSaturation="-15"
            crs:BlueHue="+5"
            crs:BlueSaturation="-20"
            crs:SplitToningShadowHue="220"
            crs:SplitToningShadowSaturation="5"
            crs:SplitToningHighlightHue="40"
            crs:SplitToningHighlightSaturation="3"
            crs:SplitToningBalance="-30"
            crs:ParametricShadows="0"
            crs:ParametricDarks="0"
            crs:ParametricLights="0"
            crs:ParametricHighlights="0"
            crs:ParametricShadowSplit="25"
            crs:ParametricMidtoneSplit="50"
            crs:ParametricHighlightSplit="75"
            crs:Sharpening="30"
            crs:SharpenRadius="+1.0"
            crs:SharpenDetail="25"
            crs:SharpenEdgeMasking="0"
            crs:LuminanceSmoothing="5"
            crs:ColorNoiseReduction="25"
            crs:GrainAmount="15"
            crs:GrainSize="20"
            crs:GrainFrequency="50"
            crs:PostCropVignetteAmount="0"
            crs:ConvertToGrayscale="False"
            crs:Version="13.1">
         <crs:ToneCurvePV2012>
            <rdf:Seq>
               <rdf:li>0, 20</rdf:li>
               <rdf:li>64, 60</rdf:li>
               <rdf:li>128, 128</rdf:li>
               <rdf:li>192, 196</rdf:li>
               <rdf:li>255, 235</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012>
         <crs:ToneCurvePV2012Red>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Red>
         <crs:ToneCurvePV2012Green>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </Seq>
         </crs:ToneCurvePV2012Green>
         <crs:ToneCurvePV2012Blue>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Blue>
      </rdf:Description>
   </rdf:RDF>
</x:xmpmeta>
"""
    with open(os.path.join("chrome-classic", filename), "w") as f:
        f.write(xmp_content)

def generate_kodak_portra_400_preset(filename="kodak_portra_400.xmp"):
    """
    Generates a Lightroom preset in .xmp format for a Kodak Portra 400 film look.
    """
    xmp_content = """<x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 5.6-c140 79.160451, 2017/05/06-01:08:21        ">
   <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
      <rdf:Description rdf:about=""
            xmlns:crs="http://ns.adobe.com/camera-raw-settings/1.0/"
            crs:PresetType="Normal"
            crs:Cluster=""
            crs:UUID="D7C5B4A3-4E81-4A28-8C4D-4E6A5A3D4E4F"
            crs:SupportsAmount="False"
            crs:SupportsColor="True"
            crs:SupportsMonochrome="True"
            crs:SupportsHighDynamicRange="True"
            crs:SupportsNormalDynamicRange="True"
            crs:SupportsSceneReferred="True"
            crs:SupportsOutputReferred="True"
            crs:CameraModelRestriction=""
            crs:CameraSerialNumberRestriction=""
            crs:LensProfileEnable="0"
            crs:LensProfileSetup="0"
            crs:LensProfileFilename=""
            crs:LensProfileName=""
            crs:LensProfileAutomated="False"
            crs:LensProfileDistortionScale="100"
            crs:LensProfileVignettingScale="100"
            crs:HasSettings="True"
            crs:HasCrop="False"
            crs:AlreadyApplied="False"
            crs:ToneCurveName="Linear"
            crs:ToneCurveName2012="Linear"
            crs:LookName=""
            crs:LookAmount="1"
            crs:Saturation="-15"
            crs:Vibrance="+10"
            crs:ShadowTint="-6"
            crs:RedHue="+2"
            crs:RedSaturation="-5"
            crs:GreenHue="-4"
            crs:GreenSaturation="-6"
            crs:BlueHue="+4"
            crs:BlueSaturation="-8"
            crs:SplitToningShadowHue="30"
            crs:SplitToningShadowSaturation="8"
            crs:SplitToningHighlightHue="50"
            crs:SplitToningHighlightSaturation="4"
            crs:SplitToningBalance="+10"
            crs:ParametricShadows="0"
            crs:ParametricDarks="0"
            crs:ParametricLights="0"
            crs:ParametricHighlights="0"
            crs:ParametricShadowSplit="25"
            crs:ParametricMidtoneSplit="50"
            crs:ParametricHighlightSplit="75"
            crs:Sharpening="35"
            crs:SharpenRadius="+1.0"
            crs:SharpenDetail="25"
            crs:SharpenEdgeMasking="0"
            crs:LuminanceSmoothing="15"
            crs:ColorNoiseReduction="25"
            crs:GrainAmount="25"
            crs:GrainSize="30"
            crs:GrainFrequency="50"
            crs:PostCropVignetteAmount="-5"
            crs:ConvertToGrayscale="False"
            crs:Version="13.1">
         <crs:ToneCurvePV2012>
            <rdf:Seq>
               <rdf:li>0, 5</rdf:li>
               <rdf:li>64, 66</rdf:li>
               <rdf:li>128, 128</rdf:li>
               <rdf:li>192, 192</rdf:li>
               <rdf:li>255, 250</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012>
         <crs:ToneCurvePV2012Red>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Red>
         <crs:ToneCurvePV2012Green>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </Seq>
         </crs:ToneCurvePV2012Green>
         <crs:ToneCurvePV2012Blue>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Blue>
      </rdf:Description>
   </rdf:RDF>
</x:xmpmeta>
"""
    with open(os.path.join("kodak-portra-400", filename), "w") as f:
        f.write(xmp_content)

def generate_ilford_hp5_plus_400_preset(filename="ilford_hp5_plus_400.xmp"):
    """
    Generates a Lightroom preset in .xmp format for an Ilford HP5 Plus 400 film look.
    """
    xmp_content = """<x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 5.6-c140 79.160451, 2017/05/06-01:08:21        ">
   <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
      <rdf:Description rdf:about=""
            xmlns:crs="http://ns.adobe.com/camera-raw-settings/1.0/"
            crs:PresetType="Normal"
            crs:Cluster=""
            crs:UUID="B2A1B4E5-4D7C-4B8A-9A8C-4E6A5A3D4E4F"
            crs:SupportsAmount="False"
            crs:SupportsColor="True"
            crs:SupportsMonochrome="True"
            crs:SupportsHighDynamicRange="True"
            crs:SupportsNormalDynamicRange="True"
            crs:SupportsSceneReferred="True"
            crs:SupportsOutputReferred="True"
            crs:CameraModelRestriction=""
            crs:CameraSerialNumberRestriction=""
            crs:LensProfileEnable="0"
            crs:LensProfileSetup="0"
            crs:LensProfileFilename=""
            crs:LensProfileName=""
            crs:LensProfileAutomated="False"
            crs:LensProfileDistortionScale="100"
            crs:LensProfileVignettingScale="100"
            crs:HasSettings="True"
            crs:HasCrop="False"
            crs:AlreadyApplied="False"
            crs:ToneCurveName="Linear"
            crs:ToneCurveName2012="Linear"
            crs:LookName=""
            crs:LookAmount="1"
            crs:Saturation="0"
            crs:Vibrance="0"
            crs:ShadowTint="0"
            crs:RedHue="0"
            crs:RedSaturation="0"
            crs:GreenHue="0"
            crs:GreenSaturation="0"
            crs:BlueHue="0"
            crs:BlueSaturation="0"
            crs:SplitToningShadowHue="0"
            crs:SplitToningShadowSaturation="0"
            crs:SplitToningHighlightHue="0"
            crs:SplitToningHighlightSaturation="0"
            crs:SplitToningBalance="0"
            crs:ParametricShadows="0"
            crs:ParametricDarks="0"
            crs:ParametricLights="0"
            crs:ParametricHighlights="0"
            crs:ParametricShadowSplit="25"
            crs:ParametricMidtoneSplit="50"
            crs:ParametricHighlightSplit="75"
            crs:Sharpening="40"
            crs:SharpenRadius="+1.2"
            crs:SharpenDetail="30"
            crs:SharpenEdgeMasking="0"
            crs:LuminanceSmoothing="0"
            crs:ColorNoiseReduction="0"
            crs:GrainAmount="40"
            crs:GrainSize="45"
            crs:GrainFrequency="50"
            crs:PostCropVignetteAmount="-15"
            crs:ConvertToGrayscale="True"
            crs:Version="13.1">
         <crs:ToneCurvePV2012>
            <rdf:Seq>
               <rdf:li>0, 15</rdf:li>
               <rdf:li>64, 58</rdf:li>
               <rdf:li>128, 128</rdf:li>
               <rdf:li>192, 198</rdf:li>
               <rdf:li>255, 240</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012>
         <crs:ToneCurvePV2012Red>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Red>
         <crs:ToneCurvePV2012Green>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </Seq>
         </crs:ToneCurvePV2012Green>
         <crs:ToneCurvePV2012Blue>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Blue>
      </rdf:Description>
   </rdf:RDF>
</x:xmpmeta>
"""
    with open(os.path.join("ilford-hp5-plus-400", filename), "w") as f:
        f.write(xmp_content)

def generate_agfa_vista_200_preset(filename="agfa_vista_200.xmp"):
    """
    Generates a Lightroom preset in .xmp format for an Agfa Vista 200 film look.
    """
    xmp_content = """<x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 5.6-c140 79.160451, 2017/05/06-01:08:21        ">
   <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
      <rdf:Description rdf:about=""
            xmlns:crs="http://ns.adobe.com/camera-raw-settings/1.0/"
            crs:PresetType="Normal"
            crs:Cluster=""
            crs:UUID="E3A2B1C4-4D7C-4B8A-9A8C-4E6A5A3D4E4F"
            crs:SupportsAmount="False"
            crs:SupportsColor="True"
            crs:SupportsMonochrome="True"
            crs:SupportsHighDynamicRange="True"
            crs:SupportsNormalDynamicRange="True"
            crs:SupportsSceneReferred="True"
            crs:SupportsOutputReferred="True"
            crs:CameraModelRestriction=""
            crs:CameraSerialNumberRestriction=""
            crs:LensProfileEnable="0"
            crs:LensProfileSetup="0"
            crs:LensProfileFilename=""
            crs:LensProfileName=""
            crs:LensProfileAutomated="False"
            crs:LensProfileDistortionScale="100"
            crs:LensProfileVignettingScale="100"
            crs:HasSettings="True"
            crs:HasCrop="False"
            crs:AlreadyApplied="False"
            crs:ToneCurveName="Linear"
            crs:ToneCurveName2012="Linear"
            crs:LookName=""
            crs:LookAmount="1"
            crs:Saturation="+5"
            crs:Vibrance="+10"
            crs:ShadowTint="+8"
            crs:RedHue="+6"
            crs:RedSaturation="+10"
            crs:GreenHue="-2"
            crs:GreenSaturation="+5"
            crs:BlueHue="-4"
            crs:BlueSaturation="+5"
            crs:SplitToningShadowHue="20"
            crs:SplitToningShadowSaturation="6"
            crs:SplitToningHighlightHue="30"
            crs:SplitToningHighlightSaturation="4"
            crs:SplitToningBalance="+15"
            crs:ParametricShadows="0"
            crs:ParametricDarks="0"
            crs:ParametricLights="0"
            crs:ParametricHighlights="0"
            crs:ParametricShadowSplit="25"
            crs:ParametricMidtoneSplit="50"
            crs:ParametricHighlightSplit="75"
            crs:Sharpening="30"
            crs:SharpenRadius="+1.0"
            crs:SharpenDetail="25"
            crs:SharpenEdgeMasking="0"
            crs:LuminanceSmoothing="10"
            crs:ColorNoiseReduction="25"
            crs:GrainAmount="20"
            crs:GrainSize="25"
            crs:GrainFrequency="50"
            crs:PostCropVignetteAmount="0"
            crs:ConvertToGrayscale="False"
            crs:Version="13.1">
         <crs:ToneCurvePV2012>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>64, 68</rdf:li>
               <rdf:li>128, 128</rdf:li>
               <rdf:li>192, 194</rdf:li>
               <rdf:li>255, 255</li>
            </rdf:Seq>
         </crs:ToneCurvePV2012>
         <crs:ToneCurvePV2012Red>
            <rdf:Seq>
               <rdf:li>0, 5</rdf:li>
               <rdf:li>255, 250</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Red>
         <crs:ToneCurvePV2012Green>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </Seq>
         </crs:ToneCurvePV2012Green>
         <crs:ToneCurvePV2012Blue>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Blue>
      </rdf:Description>
   </rdf:RDF>
</x:xmpmeta>
"""
    with open(os.path.join("agfa-vista-200", filename), "w") as f:
        f.write(xmp_content)

def generate_fuji_reala_ace_preset(filename="fuji_reala_ace.xmp"):
    """
    Generates a Lightroom preset in .xmp format for a Fuji Reala Ace film look.
    """
    xmp_content = """<x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 5.6-c140 79.160451, 2017/05/06-01:08:21        ">
   <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
      <rdf:Description rdf:about=""
            xmlns:crs="http://ns.adobe.com/camera-raw-settings/1.0/"
            crs:PresetType="Normal"
            crs:Cluster=""
            crs:UUID="F1A2B3C4-5D6E-7F8A-9B0C-1D2E3F4A5B6C"
            crs:SupportsAmount="False"
            crs:SupportsColor="True"
            crs:SupportsMonochrome="True"
            crs:SupportsHighDynamicRange="True"
            crs:SupportsNormalDynamicRange="True"
            crs:SupportsSceneReferred="True"
            crs:SupportsOutputReferred="True"
            crs:CameraModelRestriction=""
            crs:CameraSerialNumberRestriction=""
            crs:LensProfileEnable="0"
            crs:LensProfileSetup="0"
            crs:LensProfileFilename=""
            crs:LensProfileName=""
            crs:LensProfileAutomated="False"
            crs:LensProfileDistortionScale="100"
            crs:LensProfileVignettingScale="100"
            crs:HasSettings="True"
            crs:HasCrop="False"
            crs:AlreadyApplied="False"
            crs:ToneCurveName="Linear"
            crs:ToneCurveName2012="Linear"
            crs:LookName=""
            crs:LookAmount="1"
            crs:Saturation="+10"
            crs:Vibrance="+5"
            crs:ShadowTint="+5"
            crs:RedHue="+2"
            crs:RedSaturation="+5"
            crs:GreenHue="-2"
            crs:GreenSaturation="+3"
            crs:BlueHue="+3"
            crs:BlueSaturation="+5"
            crs:SplitToningShadowHue="45"
            crs:SplitToningShadowSaturation="5"
            crs:SplitToningHighlightHue="55"
            crs:SplitToningHighlightSaturation="3"
            crs:SplitToningBalance="0"
            crs:ParametricShadows="0"
            crs:ParametricDarks="0"
            crs:ParametricLights="0"
            crs:ParametricHighlights="0"
            crs:ParametricShadowSplit="25"
            crs:ParametricMidtoneSplit="50"
            crs:ParametricHighlightSplit="75"
            crs:Sharpening="35"
            crs:SharpenRadius="+1.0"
            crs:SharpenDetail="25"
            crs:SharpenEdgeMasking="0"
            crs:LuminanceSmoothing="10"
            crs:ColorNoiseReduction="25"
            crs:GrainAmount="20"
            crs:GrainSize="25"
            crs:GrainFrequency="50"
            crs:PostCropVignetteAmount="-5"
            crs:ConvertToGrayscale="False"
            crs:Version="13.1">
         <crs:ToneCurvePV2012>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>64, 64</rdf:li>
               <rdf:li>128, 128</rdf:li>
               <rdf:li>192, 192</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012>
         <crs:ToneCurvePV2012Red>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Red>
         <crs:ToneCurvePV2012Green>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </Seq>
         </crs:ToneCurvePV2012Green>
         <crs:ToneCurvePV2012Blue>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Blue>
      </rdf:Description>
   </rdf:RDF>
</x:xmpmeta>
"""
    with open(os.path.join("fuji-reala-ace", filename), "w") as f:
        f.write(xmp_content)

def generate_sooc_sony_auto_preset(filename="sooc_sony_auto.xmp"):
    """
    Generates a Lightroom preset in .xmp format that mimics the Sony SOOC look.
    """
    xmp_content = """<x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 5.6-c140 79.160451, 2017/05/06-01:08:21        ">
   <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
      <rdf:Description rdf:about=""
            xmlns:crs="http://ns.adobe.com/camera-raw-settings/1.0/"
            crs:PresetType="Normal"
            crs:Cluster=""
            crs:UUID="A1B2C3D4-E5F6-7A8B-9C0D-1E2F3A4B5C6D"
            crs:SupportsAmount="False"
            crs:SupportsColor="True"
            crs:SupportsMonochrome="True"
            crs:SupportsHighDynamicRange="True"
            crs:SupportsNormalDynamicRange="True"
            crs:SupportsSceneReferred="True"
            crs:SupportsOutputReferred="True"
            crs:CameraModelRestriction=""
            crs:CameraSerialNumberRestriction=""
            crs:LensProfileEnable="1"
            crs:LensProfileSetup="0"
            crs:LensProfileFilename=""
            crs:LensProfileName="Adobe (Sony)"
            crs:LensProfileAutomated="True"
            crs:LensProfileDistortionScale="100"
            crs:LensProfileVignettingScale="100"
            crs:HasSettings="True"
            crs:HasCrop="False"
            crs:AlreadyApplied="False"
            crs:ToneCurveName="Linear"
            crs:ToneCurveName2012="Linear"
            crs:LookName=""
            crs:LookAmount="1"
            crs:Saturation="+5"
            crs:Vibrance="+5"
            crs:ShadowTint="-2"
            crs:RedHue="0"
            crs:RedSaturation="0"
            crs:GreenHue="-2"
            crs:GreenSaturation="+2"
            crs:BlueHue="+2"
            crs:BlueSaturation="+5"
            crs:SplitToningShadowHue="220"
            crs:SplitToningShadowSaturation="2"
            crs:SplitToningHighlightHue="0"
            crs:SplitToningHighlightSaturation="0"
            crs:SplitToningBalance="0"
            crs:ParametricShadows="+10"
            crs:ParametricDarks="-5"
            crs:ParametricLights="+5"
            crs:ParametricHighlights="-10"
            crs:ParametricShadowSplit="25"
            crs:ParametricMidtoneSplit="50"
            crs:ParametricHighlightSplit="75"
            crs:Sharpening="50"
            crs:SharpenRadius="+1.2"
            crs:SharpenDetail="30"
            crs:SharpenEdgeMasking="0"
            crs:LuminanceSmoothing="5"
            crs:ColorNoiseReduction="25"
            crs:GrainAmount="0"
            crs:PostCropVignetteAmount="0"
            crs:ConvertToGrayscale="False"
            crs:Version="13.1">
         <crs:ToneCurvePV2012>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012>
         <crs:ToneCurvePV2012Red>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Red>
         <crs:ToneCurvePV2012Green>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </Seq>
         </crs:ToneCurvePV2012Green>
         <crs:ToneCurvePV2012Blue>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Blue>
      </rdf:Description>
   </rdf:RDF>
</x:xmpmeta>
"""
    with open(os.path.join("sooc-sony-auto", filename), "w") as f:
        f.write(xmp_content)

def generate_sooc_iphone_auto_preset(filename="sooc_iphone_auto.xmp"):
    """
    Generates a Lightroom preset in .xmp format that mimics the iPhone SOOC look.
    """
    xmp_content = """<x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 5.6-c140 79.160451, 2017/05/06-01:08:21        ">
   <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
      <rdf:Description rdf:about=""
            xmlns:crs="http://ns.adobe.com/camera-raw-settings/1.0/"
            crs:PresetType="Normal"
            crs:Cluster=""
            crs:UUID="B2C3D4E5-F6A7-8B9C-0D1E-2F3A4B5C6D7E"
            crs:SupportsAmount="False"
            crs:SupportsColor="True"
            crs:SupportsMonochrome="True"
            crs:SupportsHighDynamicRange="True"
            crs:SupportsNormalDynamicRange="True"
            crs:SupportsSceneReferred="True"
            crs:SupportsOutputReferred="True"
            crs:CameraModelRestriction=""
            crs:CameraSerialNumberRestriction=""
            crs:LensProfileEnable="1"
            crs:LensProfileSetup="0"
            crs:LensProfileFilename=""
            crs:LensProfileName="Adobe (Apple)"
            crs:LensProfileAutomated="True"
            crs:LensProfileDistortionScale="100"
            crs:LensProfileVignettingScale="100"
            crs:HasSettings="True"
            crs:HasCrop="False"
            crs:AlreadyApplied="False"
            crs:ToneCurveName="Linear"
            crs:ToneCurveName2012="Linear"
            crs:LookName=""
            crs:LookAmount="1"
            crs:Clarity2012="+15"
            crs:Dehaze="+10"
            crs:Saturation="+10"
            crs:Vibrance="+15"
            crs:ShadowTint="0"
            crs:RedHue="0"
            crs:RedSaturation="0"
            crs:GreenHue="0"
            crs:GreenSaturation="0"
            crs:BlueHue="0"
            crs:BlueSaturation="0"
            crs:SplitToningShadowHue="0"
            crs:SplitToningShadowSaturation="0"
            crs:SplitToningHighlightHue="0"
            crs:SplitToningHighlightSaturation="0"
            crs:SplitToningBalance="0"
            crs:ParametricShadows="+20"
            crs:ParametricDarks="-10"
            crs:ParametricLights="+10"
            crs:ParametricHighlights="-20"
            crs:ParametricShadowSplit="25"
            crs:ParametricMidtoneSplit="50"
            crs:ParametricHighlightSplit="75"
            crs:Sharpening="60"
            crs:SharpenRadius="+1.0"
            crs:SharpenDetail="25"
            crs:SharpenEdgeMasking="0"
            crs:LuminanceSmoothing="10"
            crs:ColorNoiseReduction="25"
            crs:GrainAmount="0"
            crs:PostCropVignetteAmount="0"
            crs:ConvertToGrayscale="False"
            crs:Version="13.1">
         <crs:ToneCurvePV2012>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012>
         <crs:ToneCurvePV2012Red>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Red>
         <crs:ToneCurvePV2012Green>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </Seq>
         </crs:ToneCurvePV2012Green>
         <crs:ToneCurvePV2012Blue>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Blue>
      </rdf:Description>
   </rdf:RDF>
</x:xmpmeta>
"""
    with open(os.path.join("sooc-iphone-auto", filename), "w") as f:
        f.write(xmp_content)

def generate_sooc_canon_auto_preset(filename="sooc_canon_auto.xmp"):
    """
    Generates a Lightroom preset in .xmp format that mimics the Canon SOOC look.
    """
    xmp_content = """<x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 5.6-c140 79.160451, 2017/05/06-01:08:21        ">
   <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
      <rdf:Description rdf:about=""
            xmlns:crs="http://ns.adobe.com/camera-raw-settings/1.0/"
            crs:PresetType="Normal"
            crs:Cluster=""
            crs:UUID="C3D4E5F6-A7B8-9C0D-1E2F-3A4B5C6D7E8F"
            crs:SupportsAmount="False"
            crs:SupportsColor="True"
            crs:SupportsMonochrome="True"
            crs:SupportsHighDynamicRange="True"
            crs:SupportsNormalDynamicRange="True"
            crs:SupportsSceneReferred="True"
            crs:SupportsOutputReferred="True"
            crs:CameraModelRestriction=""
            crs:CameraSerialNumberRestriction=""
            crs:LensProfileEnable="1"
            crs:LensProfileSetup="0"
            crs:LensProfileFilename=""
            crs:LensProfileName="Adobe (Canon)"
            crs:LensProfileAutomated="True"
            crs:LensProfileDistortionScale="100"
            crs:LensProfileVignettingScale="100"
            crs:HasSettings="True"
            crs:HasCrop="False"
            crs:AlreadyApplied="False"
            crs:ToneCurveName="Linear"
            crs:ToneCurveName2012="Linear"
            crs:LookName=""
            crs:LookAmount="1"
            crs:Saturation="+5"
            crs:Vibrance="+10"
            crs:ShadowTint="+4"
            crs:RedHue="+2"
            crs:RedSaturation="+5"
            crs:GreenHue="0"
            crs:GreenSaturation="0"
            crs:BlueHue="0"
            crs:BlueSaturation="0"
            crs:SplitToningShadowHue="30"
            crs:SplitToningShadowSaturation="4"
            crs:SplitToningHighlightHue="0"
            crs:SplitToningHighlightSaturation="0"
            crs:SplitToningBalance="0"
            crs:ParametricShadows="+5"
            crs:ParametricDarks="0"
            crs:ParametricLights="0"
            crs:ParametricHighlights="-5"
            crs:ParametricShadowSplit="25"
            crs:ParametricMidtoneSplit="50"
            crs:ParametricHighlightSplit="75"
            crs:Sharpening="45"
            crs:SharpenRadius="+1.0"
            crs:SharpenDetail="25"
            crs:SharpenEdgeMasking="0"
            crs:LuminanceSmoothing="5"
            crs:ColorNoiseReduction="25"
            crs:GrainAmount="0"
            crs:PostCropVignetteAmount="0"
            crs:ConvertToGrayscale="False"
            crs:Version="13.1">
         <crs:ToneCurvePV2012>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012>
         <crs:ToneCurvePV2012Red>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Red>
         <crs:ToneCurvePV2012Green>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </Seq>
         </crs:ToneCurvePV2012Green>
         <crs:ToneCurvePV2012Blue>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Blue>
      </rdf:Description>
   </rdf:RDF>
</x:xmpmeta>
"""
    with open(os.path.join("sooc-canon-auto", filename), "w") as f:
        f.write(xmp_content)

def generate_sooc_nikon_auto_preset(filename="sooc_nikon_auto.xmp"):
    """
    Generates a Lightroom preset in .xmp format that mimics the Nikon SOOC look.
    """
    xmp_content = """<x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 5.6-c140 79.160451, 2017/05/06-01:08:21        ">
   <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
      <rdf:Description rdf:about=""
            xmlns:crs="http://ns.adobe.com/camera-raw-settings/1.0/"
            crs:PresetType="Normal"
            crs:Cluster=""
            crs:UUID="D4E5F6A7-B8C9-0D1E-2F3A-4B5C6D7E8F9G"
            crs:SupportsAmount="False"
            crs:SupportsColor="True"
            crs:SupportsMonochrome="True"
            crs:SupportsHighDynamicRange="True"
            crs:SupportsNormalDynamicRange="True"
            crs:SupportsSceneReferred="True"
            crs:SupportsOutputReferred="True"
            crs:CameraModelRestriction=""
            crs:CameraSerialNumberRestriction=""
            crs:LensProfileEnable="1"
            crs:LensProfileSetup="0"
            crs:LensProfileFilename=""
            crs:LensProfileName="Adobe (Nikon)"
            crs:LensProfileAutomated="True"
            crs:LensProfileDistortionScale="100"
            crs:LensProfileVignettingScale="100"
            crs:HasSettings="True"
            crs:HasCrop="False"
            crs:AlreadyApplied="False"
            crs:ToneCurveName="Linear"
            crs:ToneCurveName2012="Linear"
            crs:LookName=""
            crs:LookAmount="1"
            crs:Saturation="+10"
            crs:Vibrance="+10"
            crs:ShadowTint="0"
            crs:RedHue="0"
            crs:RedSaturation="+5"
            crs:GreenHue="0"
            crs:GreenSaturation="+5"
            crs:BlueHue="0"
            crs:BlueSaturation="+5"
            crs:SplitToningShadowHue="0"
            crs:SplitToningShadowSaturation="0"
            crs:SplitToningHighlightHue="0"
            crs:SplitToningHighlightSaturation="0"
            crs:SplitToningBalance="0"
            crs:ParametricShadows="0"
            crs:ParametricDarks="0"
            crs:ParametricLights="0"
            crs:ParametricHighlights="0"
            crs:ParametricShadowSplit="25"
            crs:ParametricMidtoneSplit="50"
            crs:ParametricHighlightSplit="75"
            crs:Sharpening="55"
            crs:SharpenRadius="+1.1"
            crs:SharpenDetail="28"
            crs:SharpenEdgeMasking="0"
            crs:LuminanceSmoothing="0"
            crs:ColorNoiseReduction="20"
            crs:GrainAmount="0"
            crs:PostCropVignetteAmount="0"
            crs:ConvertToGrayscale="False"
            crs:Version="13.1">
         <crs:ToneCurvePV2012>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012>
         <crs:ToneCurvePV2012Red>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Red>
         <crs:ToneCurvePV2012Green>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </Seq>
         </crs:ToneCurvePV2012Green>
         <crs:ToneCurvePV2012Blue>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Blue>
      </rdf:Description>
   </rdf:RDF>
</x:xmpmeta>
"""
    with open(os.path.join("sooc-nikon-auto", filename), "w") as f:
        f.write(xmp_content)

def generate_fuji_negative_preset(filename="fuji_negative.xmp"):
    """
    Generates a Lightroom preset in .xmp format for a general Fuji Negative film look.
    Aims for natural colors, slight desaturation, and a smooth tonality.
    """
    xmp_content = """<x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 5.6-c140 79.160451, 2017/05/06-01:08:21        ">
   <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
      <rdf:Description rdf:about=""
            xmlns:crs="http://ns.adobe.com/camera-raw-settings/1.0/"
            crs:PresetType="Normal"
            crs:Cluster=""
            crs:UUID="AABBCCDD-EEFF-1122-3344-5566778899AA"
            crs:SupportsAmount="False"
            crs:SupportsColor="True"
            crs:SupportsMonochrome="True"
            crs:SupportsHighDynamicRange="True"
            crs:SupportsNormalDynamicRange="True"
            crs:SupportsSceneReferred="True"
            crs:SupportsOutputReferred="True"
            crs:CameraModelRestriction=""
            crs:CameraSerialNumberRestriction=""
            crs:LensProfileEnable="0"
            crs:LensProfileSetup="0"
            crs:LensProfileFilename=""
            crs:LensProfileName=""
            crs:LensProfileAutomated="False"
            crs:LensProfileDistortionScale="100"
            crs:LensProfileVignettingScale="100"
            crs:HasSettings="True"
            crs:HasCrop="False"
            crs:AlreadyApplied="False"
            crs:ToneCurveName="Linear"
            crs:ToneCurveName2012="Linear"
            crs:LookName=""
            crs:LookAmount="1"
            crs:Saturation="-5"
            crs:Vibrance="+5"
            crs:ShadowTint="0"
            crs:RedHue="0"
            crs:RedSaturation="-2"
            crs:GreenHue="0"
            crs:GreenSaturation="-2"
            crs:BlueHue="0"
            crs:BlueSaturation="-2"
            crs:SplitToningShadowHue="0"
            crs:SplitToningShadowSaturation="0"
            crs:SplitToningHighlightHue="0"
            crs:SplitToningHighlightSaturation="0"
            crs:SplitToningBalance="0"
            crs:ParametricShadows="0"
            crs:ParametricDarks="0"
            crs:ParametricLights="0"
            crs:ParametricHighlights="0"
            crs:ParametricShadowSplit="25"
            crs:ParametricMidtoneSplit="50"
            crs:ParametricHighlightSplit="75"
            crs:Sharpening="30"
            crs:SharpenRadius="+1.0"
            crs:SharpenDetail="25"
            crs:SharpenEdgeMasking="0"
            crs:LuminanceSmoothing="10"
            crs:ColorNoiseReduction="25"
            crs:GrainAmount="15"
            crs:GrainSize="20"
            crs:GrainFrequency="50"
            crs:PostCropVignetteAmount="0"
            crs:ConvertToGrayscale="False"
            crs:Version="13.1">
         <crs:ToneCurvePV2012>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012>
         <crs:ToneCurvePV2012Red>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Red>
         <crs:ToneCurvePV2012Green>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </Seq>
         </crs:ToneCurvePV2012Green>
         <crs:ToneCurvePV2012Blue>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Blue>
      </rdf:Description>
   </rdf:RDF>
</x:xmpmeta>
"""
    with open(os.path.join("fuji-negative", filename), "w") as f:
        f.write(xmp_content)

def generate_fujicolor_superia_800_preset(filename="fujicolor_superia_800.xmp"):
    """
    Generates a Lightroom preset in .xmp format for a Fujicolor Superia 800 film look.
    """
    xmp_content = """<x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 5.6-c140 79.160451, 2017/05/06-01:08:21        ">
   <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
      <rdf:Description rdf:about=""
            xmlns:crs="http://ns.adobe.com/camera-raw-settings/1.0/"
            crs:PresetType="Normal"
            crs:Cluster=""
            crs:UUID="DEADBEEF-CAFE-1122-3344-5566778899AA"
            crs:SupportsAmount="False"
            crs:SupportsColor="True"
            crs:SupportsMonochrome="True"
            crs:SupportsHighDynamicRange="True"
            crs:SupportsNormalDynamicRange="True"
            crs:SupportsSceneReferred="True"
            crs:SupportsOutputReferred="True"
            crs:CameraModelRestriction=""
            crs:CameraSerialNumberRestriction=""
            crs:LensProfileEnable="0"
            crs:LensProfileSetup="0"
            crs:LensProfileFilename=""
            crs:LensProfileName=""
            crs:LensProfileAutomated="False"
            crs:LensProfileDistortionScale="100"
            crs:LensProfileVignettingScale="100"
            crs:HasSettings="True"
            crs:HasCrop="False"
            crs:AlreadyApplied="False"
            crs:ToneCurveName="Linear"
            crs:ToneCurveName2012="Linear"
            crs:LookName=""
            crs:LookAmount="1"
            crs:Saturation="+10"
            crs:Vibrance="+8"
            crs:ShadowTint="+3"
            crs:RedHue="0"
            crs:RedSaturation="+2"
            crs:GreenHue="-3"
            crs:GreenSaturation="+4"
            crs:BlueHue="+4"
            crs:BlueSaturation="+6"
            crs:SplitToningShadowHue="210"
            crs:SplitToningShadowSaturation="4"
            crs:SplitToningHighlightHue="40"
            crs:SplitToningHighlightSaturation="2"
            crs:SplitToningBalance="0"
            crs:ParametricShadows="+5"
            crs:ParametricDarks="0"
            crs:ParametricLights="0"
            crs:ParametricHighlights="-5"
            crs:ParametricShadowSplit="25"
            crs:ParametricMidtoneSplit="50"
            crs:ParametricHighlightSplit="75"
            crs:Sharpening="40"
            crs:SharpenRadius="+1.1"
            crs:SharpenDetail="25"
            crs:SharpenEdgeMasking="0"
            crs:LuminanceSmoothing="15"
            crs:ColorNoiseReduction="30"
            crs:GrainAmount="35"
            crs:GrainSize="40"
            crs:GrainFrequency="50"
            crs:PostCropVignetteAmount="-10"
            crs:ConvertToGrayscale="False"
            crs:Version="13.1">
         <crs:ToneCurvePV2012>
            <rdf:Seq>
               <rdf:li>0, 5</rdf:li>
               <rdf:li>64, 62</rdf:li>
               <rdf:li>128, 128</rdf:li>
               <rdf:li>192, 194</rdf:li>
               <rdf:li>255, 250</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012>
         <crs:ToneCurvePV2012Red>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Red>
         <crs:ToneCurvePV2012Green>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </Seq>
         </crs:ToneCurvePV2012Green>
         <crs:ToneCurvePV2012Blue>
            <rdf:Seq>
               <rdf:li>0, 0</rdf:li>
               <rdf:li>255, 255</rdf:li>
            </rdf:Seq>
         </crs:ToneCurvePV2012Blue>
      </rdf:Description>
   </rdf:RDF>
</x:xmpmeta>
"""
    with open(os.path.join("fujicolor-superia-800", filename), "w") as f:
        f.write(xmp_content)

if __name__ == "__main__":
    generate_fuji_vibrant_preset()
    print("Generated Fuji Vibrant preset.")
    generate_kodak_gold_400_preset()
    print("Generated Kodak Gold 400 preset.")
    generate_chrome_classic_preset()
    print("Generated Chrome Classic preset.")
    generate_kodak_portra_400_preset()
    print("Generated Kodak Portra 400 preset.")
    generate_ilford_hp5_plus_400_preset()
    print("Generated Ilford HP5 Plus 400 preset.")
    generate_agfa_vista_200_preset()
    print("Generated Agfa Vista 200 preset.")
    generate_fuji_reala_ace_preset()
    print("Generated Fuji Reala Ace preset.")
    generate_sooc_sony_auto_preset()
    print("Generated SOOC Sony Auto preset.")
    generate_sooc_iphone_auto_preset()
    print("Generated SOOC iPhone Auto preset.")
    generate_sooc_canon_auto_preset()
    print("Generated SOOC Canon Auto preset.")
    generate_sooc_nikon_auto_preset()
    print("Generated SOOC Nikon Auto preset.")
    generate_fuji_negative_preset()
    print("Generated Fuji Negative preset.")
    generate_fujicolor_superia_800_preset()
    print("Generated Fujicolor Superia 800 preset.")

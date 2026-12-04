"""Scaffold Incantum Learning Data Workspace & Topic/Subtopic Folder Hierarchy."""
import json
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(r"d:\(Database")
DATA = ROOT / "data"
VERIFIED = DATA / "12_verified_knowledge"

PIPELINE_DIRS = [
    "00_source_manifests",
    "01_raw_metadata",
    "02_raw_permitted_files",
    "03_extracted_text",
    "04_structured_markdown",
    "05_structured_json",
    "06_code_examples",
    "07_equations",
    "08_diagram_models",
    "09_video_transcripts",
    "10_instagram_ocr",
    "11_uiux_research",
    "12_verified_knowledge",
    "13_visual_and_video_prompts",   # NEW: Brand-original AI image & video regeneration prompts
    "14_embeddings",                 # Post-collection
    "15_training_datasets",          # Post-collection
    "16_evaluation_datasets",        # Post-collection
    "tmp_staging",
    "99_quarantine",
]

TAXONOMY = {
    "01_Computer_Science/01_Programming_Languages/01_Python": [
        "01_Syntax_and_Basics", "02_Variables_and_Data_Types", "03_Operators",
        "04_Control_Flow_and_Loops", "05_Functions_and_Lambda", "06_Data_Structures_BuiltIn",
        "07_OOP", "08_Modules_and_Packages", "09_File_Handling",
        "10_Exceptions_and_Testing", "11_Decorators_and_Generators", "12_Async_and_Concurrency",
    ],
    "01_Computer_Science/01_Programming_Languages/02_Java": [
        "01_Basics_and_JVM", "02_Control_Flow", "03_OOP_and_Interfaces",
        "04_Collections_Framework", "05_Exceptions", "06_Streams_and_Lambdas",
        "07_Multithreading", "08_JDBC_and_Spring_Boot",
    ],
    "01_Computer_Science/01_Programming_Languages/03_C_and_CPP": [
        "01_C_Basics", "02_Pointers_and_Memory", "03_Structs_and_Unions",
        "04_CPP_OOP", "05_STL_Containers_and_Algorithms", "06_Templates_and_Smart_Pointers",
    ],
    "01_Computer_Science/01_Programming_Languages/04_JavaScript_and_TypeScript": [
        "01_JS_Fundamentals", "02_DOM_and_Events", "03_Closures_and_Prototypes",
        "04_Async_Promises_Await", "05_ES6_Modules", "06_TypeScript_Types_and_Generics",
    ],
    "01_Computer_Science/01_Programming_Languages/05_Web_Core_HTML_CSS": [
        "01_Semantic_HTML5", "02_Forms_and_Accessibility", "03_CSS_Box_Model_Flex_Grid",
        "04_Responsive_Design", "05_Animations_and_Variables", "06_Tailwind_CSS",
    ],
    "01_Computer_Science/01_Programming_Languages/06_SQL_and_Databases": [
        "01_DDL_DML_DQL", "02_Joins_and_Subqueries", "03_Indexing_and_Query_Plans",
        "04_Normalization", "05_Transactions_and_ACID", "06_PostgreSQL_and_NoSQL",
    ],
    "01_Computer_Science/01_Programming_Languages/07_Modern_Systems_Languages": [
        "01_Rust", "02_Go", "03_CSharp", "04_Kotlin", "05_Swift", "06_PHP", "07_Dart", "08_Bash_and_Shell", "09_Assembly",
    ],
    "01_Computer_Science/02_Data_Structures_and_Algorithms/01_Complexity_Analysis": [
        "01_Big_O_Omega_Theta", "02_Recurrence_Relations", "03_Amortized_Analysis",
    ],
    "01_Computer_Science/02_Data_Structures_and_Algorithms/02_Linear_Structures": [
        "01_Arrays_and_Matrices", "02_Strings_and_Pattern_Matching", "03_Linked_Lists",
        "04_Stacks", "05_Queues_and_Deques", "06_Hashing_and_HashMaps",
    ],
    "01_Computer_Science/02_Data_Structures_and_Algorithms/03_Non_Linear_Structures": [
        "01_Binary_Trees", "02_BST_AVL_RedBlack", "03_Heaps_and_Priority_Queues",
        "04_Tries", "05_Segment_and_Fenwick_Trees", "06_Graphs_and_Representations",
    ],
    "01_Computer_Science/02_Data_Structures_and_Algorithms/04_Core_Algorithms": [
        "01_Searching_Linear_Binary", "02_Sorting_Algorithms", "03_Recursion_and_Backtracking",
        "04_Divide_and_Conquer", "05_Greedy_Algorithms", "06_Dynamic_Programming",
        "07_Graph_Algorithms", "08_Bit_Manipulation",
    ],
    "01_Computer_Science/02_Data_Structures_and_Algorithms/05_Algorithm_Visualizations": [
        "01_VisuAlgo_References", "02_Algorithm_Visualizer_References", "03_USFCA_References", "04_Reconstructed_Flowcharts",
    ],
    "01_Computer_Science/03_Computer_Fundamentals/01_Digital_Logic_and_Circuits": [
        "01_Number_Systems", "02_Boolean_Algebra", "03_Logic_Gates", "04_K_Maps",
        "05_Combinational_Circuits", "06_Sequential_Circuits",
    ],
    "01_Computer_Science/03_Computer_Fundamentals/02_Computer_Architecture": [
        "01_CPU_and_ISA", "02_Pipelining", "03_Memory_Hierarchy", "04_IO_Organization",
    ],
    "01_Computer_Science/03_Computer_Fundamentals/03_Operating_Systems": [
        "01_Processes_and_Threads", "02_CPU_Scheduling", "03_Synchronization_and_Deadlocks",
        "04_Memory_Management", "05_File_Systems", "06_Linux_Fundamentals",
    ],
    "01_Computer_Science/03_Computer_Fundamentals/04_Computer_Networks": [
        "01_OSI_and_TCPIP", "02_IP_and_Subnetting", "03_Routing_Protocols", "04_TCP_UDP_HTTP_DNS", "05_Network_Security",
    ],
    "01_Computer_Science/03_Computer_Fundamentals/05_DBMS_and_Compilers": [
        "01_ER_Modelling", "02_Relational_Algebra", "03_Concurrency_and_Recovery", "04_Compiler_Design",
    ],
    "01_Computer_Science/04_Software_Engineering_Web_Cloud/01_Frontend_Frameworks": [
        "01_React", "02_NextJS", "03_Vue_and_Angular", "04_Vite_and_Build_Tools", "05_UI_UX_Principles",
    ],
    "01_Computer_Science/04_Software_Engineering_Web_Cloud/02_Backend_and_APIs": [
        "01_FastAPI_Python", "02_Node_and_Express", "03_Django_and_Flask", "04_Spring_Boot", "05_REST_GraphQL_Webhooks", "06_Auth_OAuth2_JWT",
    ],
    "01_Computer_Science/04_Software_Engineering_Web_Cloud/03_System_Design_and_Arch": [
        "01_Scalability_Load_Balancing", "02_Caching_and_CDN", "03_Message_Queues", "04_Microservices", "05_Design_Patterns",
    ],
    "01_Computer_Science/04_Software_Engineering_Web_Cloud/04_DevOps_and_Cloud": [
        "01_Git_and_GitHub", "02_Docker_and_Containers", "03_Kubernetes", "04_CI_CD_Pipelines", "05_AWS_Azure_GCP", "06_Monitoring_and_Logging",
    ],
    "01_Computer_Science/05_AI_Data_Science_and_Cybersecurity/01_AI_and_Machine_Learning": [
        "01_Math_for_AI", "02_NumPy_Pandas_Visualization", "03_Supervised_Unsupervised_ML",
        "04_Deep_Learning", "05_NLP_and_Transformers", "06_Computer_Vision", "07_Generative_AI_RAG_Agents", "08_MLOps",
    ],
    "01_Computer_Science/05_AI_Data_Science_and_Cybersecurity/02_Cybersecurity_Defensive": [
        "01_Security_Fundamentals", "02_Linux_Network_Security", "03_Web_Security_OWASP",
        "04_Cryptography", "05_Digital_Forensics", "06_Secure_Coding", "07_Authorized_CTF_Labs",
    ],
    "02_Mathematics/01_Core_Mathematics": [
        "01_Arithmetic_Number_Theory", "02_Algebra", "03_Geometry_Mensuration", "04_Trigonometry",
        "05_Calculus", "06_Linear_Algebra", "07_Probability_Statistics", "08_Discrete_Mathematics", "09_Engineering_Mathematics",
    ],
    "03_Aptitude_and_Reasoning/01_Quantitative_Aptitude": [
        "01_Number_System", "02_HCF_LCM_Simplification", "03_Percentage", "04_Profit_and_Loss",
        "05_Ratio_and_Proportion", "06_Average", "07_Time_and_Work_Pipes", "08_Time_Speed_Distance",
        "09_Simple_Compound_Interest", "10_Mixtures_Alligation", "11_Partnership", "12_Problems_on_Ages",
        "13_Probability", "14_Permutation_Combination", "15_Data_Interpretation", "16_Mensuration", "17_Logarithms_Clocks",
    ],
    "03_Aptitude_and_Reasoning/02_Logical_and_Verbal_Reasoning": [
        "01_Number_Alphabet_Series", "02_Coding_Decoding", "03_Blood_Relations", "04_Direction_Sense",
        "05_Seating_Arrangements", "06_Syllogisms", "07_Statements_Assumptions_Conclusions",
        "08_Inequalities", "09_Puzzles", "10_Clocks_Calendars", "11_Ranking_Order",
        "12_Analogy_Classification", "13_Venn_Diagrams", "14_Input_Output_Data_Sufficiency",
    ],
    "03_Aptitude_and_Reasoning/03_Non_Verbal_Reasoning": [
        "01_Figure_Series", "02_Mirror_Water_Images", "03_Paper_Folding_Cutting",
        "04_Cube_and_Dice", "05_Embedded_Figures", "06_Pattern_Completion",
    ],
    "04_Competitive_Examinations/01_Indian_and_Global_Exams": [
        "01_TNPSC", "02_GATE", "03_TET_TRB", "04_Banking_IBPS_SBI", "05_RRB",
        "06_SSC", "07_UPSC", "08_NEET", "09_CAT", "10_Campus_Placements",
    ],
    "04_Competitive_Examinations/02_Company_Specific_Prep": [
        "01_TCS", "02_Infosys", "03_Wipro", "04_Accenture", "05_Cognizant", "06_Capgemini", "07_Product_Companies",
    ],
    "05_English_and_Tamil_Language/01_English_Grammar_and_Verbal": [
        "01_Parts_of_Speech", "02_Tenses", "03_Articles_Prepositions", "04_Active_Passive_Voice",
        "05_Direct_Indirect_Speech", "06_Sentence_Correction_Error_Detection", "07_Para_Jumbles",
        "08_Reading_Comprehension", "09_Vocabulary_Synonyms_Antonyms", "10_Idioms_Phrases", "11_Communication_Skills",
    ],
    "05_English_and_Tamil_Language/02_Tamil_Technical_Resources": [
        "01_Tamil_Programming_Guides", "02_Tamil_CS_Science_Ebooks", "03_English_Tamil_Terminology", "04_Bilingual_Lesson_Notes",
    ],
    "06_Game_3D_and_Media_Development/01_Game_Engines": [
        "01_Unity_CSharp", "02_Unreal_Engine", "03_Godot_GDScript", "04_Game_Physics_Multiplayer",
    ],
    "06_Game_3D_and_Media_Development/02_3D_and_2D_Art": [
        "01_Blender_Modelling_Sculpting", "02_UV_Texturing_Substance", "03_Rigging_Animation",
        "04_Lighting_Rendering", "05_2D_UI_Figma_Design",
    ],
    "07_Engineering_and_Core_Sciences/01_Engineering_Branches": [
        "01_Electrical", "02_Electronics_Embedded_IoT", "03_Mechanical", "04_Civil", "05_Robotics",
    ],
    "07_Engineering_and_Core_Sciences/02_Core_Sciences": [
        "01_Physics", "02_Chemistry", "03_Biology_NEET",
    ],
    "08_Career_and_Interview_Prep/01_Interview_Tracks": [
        "01_HR_Interview_Questions", "02_Technical_CS_Interviews", "03_Coding_Interview_Patterns",
        "04_Group_Discussion", "05_Resume_Portfolio",
    ],
}

def main():
    created_pipeline = 0
    for d in PIPELINE_DIRS:
        p = DATA / d
        p.mkdir(parents=True, exist_ok=True)
        gk = p / ".gitkeep"
        if not gk.exists():
            gk.write_text("", encoding="utf-8")
        created_pipeline += 1

    for extra_dir in ["evidence", "source_registry", "reports/eda_reports", "reports/storage_reports", "scripts"]:
        p = ROOT / extra_dir
        p.mkdir(parents=True, exist_ok=True)
        gk = p / ".gitkeep"
        if not gk.exists():
            gk.write_text("", encoding="utf-8")

    leaf_count = 0
    for parent_rel, subtopics in TAXONOMY.items():
        for sub in subtopics:
            leaf = VERIFIED / parent_rel / sub
            leaf.mkdir(parents=True, exist_ok=True)
            manifest = leaf / "topic_manifest.json"
            if not manifest.exists():
                parts = (parent_rel + "/" + sub).split("/")
                manifest.write_text(json.dumps({
                    "topic_path": f"{parent_rel}/{sub}",
                    "domain": parts[0],
                    "subject": parts[1] if len(parts) > 1 else "",
                    "topic": parts[2] if len(parts) > 2 else "",
                    "subtopic": parts[-1],
                    "languages": ["en", "ta"],
                    "status": "initialized",
                    "artifacts": {
                        "lessons_count": 0,
                        "code_examples_count": 0,
                        "equations_count": 0,
                        "diagrams_count": 0,
                        "questions_count": 0,
                        "video_transcripts_count": 0,
                        "instagram_notes_count": 0,
                        "visual_prompts_count": 0,
                    },
                    "created_at": datetime.now(timezone.utc).isoformat(),
                }, indent=2), encoding="utf-8")
            leaf_count += 1

    print(f"Pipeline layers created: {created_pipeline}")
    print(f"Topic/Subtopic leaf folders created with topic_manifest.json: {leaf_count}")

if __name__ == "__main__":
    main()

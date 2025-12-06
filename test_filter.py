import sys
import os

# Add project to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'project'))

from project.filters.keywords import is_relevant_job

def test_filter_logic():
    print("🧪 Testing Job Filter Logic...\n")
    
    test_cases = [
        # Should Match
        ("Need an HTML and CSS expert", "I have a design need conversion", True),
        ("PHP Backend Developer", "Laravel project", True),
        ("Front End Developer needed", "React JS project", True),
        ("مطلوب مطور ويب لموقع جديد", "تفاصيل العمل...", True),
        ("بحث عن سكرتارية عن بعد", "ادارة ملفات وعملاء", True),
        ("Administrative Assistant", "Data entry and email management", True),
        ("Js developer", "Node.js work", True),
        
        # Should NOT Match
        ("Logo Designer", "Need a creative logo for my brand", False),
        ("Translator English to Arabic", "Translate 50 pages", False),
        ("Video Editor", "Montage for youtube", False),
        ("Voice Over Artist", "Record 5 minutes", False),
        ("Writer needed", "Write blog posts about gardening", False),
    ]
    
    passed = 0
    for title, desc, expected in test_cases:
        result = is_relevant_job(title, desc)
        status = "✅ PASS" if result == expected else "❌ FAIL"
        match_status = "MATCHED" if result else "IGNORED"
        
        print(f"{status} | Title: '{title}' -> {match_status}")
        if result != expected:
            print(f"   (Expected: {expected}, Got: {result})")
            
        if result == expected:
            passed += 1
            
    print(f"\n📊 Result: {passed}/{len(test_cases)} tests passed.")

if __name__ == "__main__":
    test_filter_logic()

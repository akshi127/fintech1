"""
Test script to verify enhanced_content_final works correctly
"""

from enhanced_content_final import generate_enhanced_content

# Test the function
try:
    result = generate_enhanced_content(
        level=1,
        module=1,
        lesson=1,
        title="What is FinTech?",
        topic="Introduction to FinTech",
        difficulty="easy",
        base_content="FinTech is financial technology..."
    )
    
    print("✅ Function works!")
    print(f"Title: {result['title']}")
    print(f"Videos count: {len(result['videos'])}")
    print(f"Articles count: {len(result['articles'])}")
    print(f"Books count: {len(result['books'])}")
    print(f"Content pages count: {len(result['content_pages'])}")
    
    print("\n✅ First video:")
    print(f"  - {result['videos'][0]['title']}")
    print(f"  - {result['videos'][0]['url']}")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()

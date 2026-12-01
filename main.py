from transformers import pipeline

# This example demonstrates how easily modern AI models can be integrated
# using open-source libraries, a key trend highlighted in the article.

def analyze_sentiment(text):
    """
    Performs sentiment analysis on the given text using a pre-trained model.
    """
    # Initialize a sentiment-analysis pipeline.
    # This downloads a pre-trained model if not already cached.
    # It represents leveraging "açık kaynaklı kütüphaneler" (open-source libraries)
    # and pre-trained models for quick AI application development.
    sentiment_pipeline = pipeline("sentiment-analysis")

    # Predict the sentiment
    result = sentiment_pipeline(text)

    # The result is a list of dictionaries, e.g., [{'label': 'POSITIVE', 'score': 0.999}]
    return result[0]

if __name__ == "__main__":
    print("Yapay Zeka Uygulama Geliştirmede Güncel Trendler: Duygu Analizi Demostrasyonu")
    print("-------------------------------------------------------------------------")
    print("Bu örnek, açık kaynaklı kütüphaneler kullanarak yapay zeka modellerini")
    print("uygulamalarınıza entegre etmenin ne kadar kolay olduğunu gösterir.")
    print("-------------------------------------------------------------------------")

    while True:
        user_input = input("\nLütfen bir metin girin (çıkmak için 'q'): ")
        if user_input.lower() == 'q':
            break

        if not user_input.strip():
            print("Boş metin girdiniz. Lütfen geçerli bir metin girin.")
            continue

        print(f"\nAnaliz ediliyor: '{user_input}'...")
        try:
            sentiment = analyze_sentiment(user_input)
            print(f"Sonuç: Etiket = {sentiment['label']}, Skor = {sentiment['score']:.4f}")
            # The article talks about "gerçekten ne tür uygulamalar yapılıyor?"
            # Sentiment analysis is a common and practical AI application.
            if sentiment['label'] == 'POSITIVE':
                print("Bu metin genellikle olumlu bir duygu ifade ediyor.")
            elif sentiment['label'] == 'NEGATIVE':
                print("Bu metin genellikle olumsuz bir duygu ifade ediyor.")
            else:
                print("Bu metin nötr veya belirsiz bir duygu ifade ediyor.")
        except Exception as e:
            print(f"Bir hata oluştu: {e}")
            print("Modeli indirmek veya çalıştırmak için internet bağlantısı gerekebilir.")
            print("Ayrıca, 'transformers' ve 'torch' (veya 'tensorflow') kütüphanelerinin yüklü olduğundan emin olun.")

    print("\nÇıkılıyor. Hoşça kalın!")

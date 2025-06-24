# I Don't Book – LLM-Powered Travel Assistant

## 1. Business Case: Making Holiday Planning Less Painful

Websites like Booking.com, Skyscanner, and Kiwi have made planning trips way easier than it used to be -- but let’s be honest, it still takes ages to dig through options, compare prices, and fill out all the forms. With LLMs becoming more powerful and accessible, there’s a real chance to rethink this whole process.

**“I Don’t Book”** is a prototype which explores that idea. Instead of juggling tabs and forms, users just chat with an AI assistant. It helps them figure out where to go, when to go, and how much it’ll cost, and could eventually handle the whole booking too.

This kind of tool could be useful in a couple of ways:
- **For regular users**: Planning a holiday becomes quicker, easier, and less overwhelming.
- **For businesses**: Airlines, hotels, and travel agencies could plug this into their websites to improve user experience and boost bookings.

---

## 2. Technical Details

The prototype is a Django web app using OpenAI’s GPT-4. Here’s what it currently does:

- Keeps track of the conversation over multiple messages  
- Uses OpenAI’s function calling to pull out structured data like:
  - Destination  
  - Travel dates  
  - Budget  
- Shows a clean, modern UI with a nice chat interface and a loading spinner so users know when it’s thinking

Right now, the assistant replies with fake (but realistic) results -- just to show how it would work. A real assistant would additionally need the following features:

- Connection to flight/hotel APIs like Kiwi or Amadeus for real-time results  
- Enable actual bookings through their APIs once users confirm everything
- Replace GPT with an open-source model like LLaMA or Mistral for more control and privacy

---

## 3. How This Could Fit Into Real Workflows

There are a couple of use cases for this proposal:

- **As a standalone site for users**: A fully conversational travel planner that makes searching and booking way easier
- **As a B2B feature**: Travel businesses could embed this on their sites to:
  - Auto-fill booking forms  
  - Handle FAQs  
  - Recommend upgrades or extras like travel insurance

---

## 4. How It Could Make Money

Here are a few monetization options:

- **Affiliate commissions** from bookings made through partner platforms (like Kiwi or Booking.com)
- **Licensing to businesses** (SaaS model) who want to offer smarter assistants on their sites
- **Premium features** for users (e.g. complex itineraries, real-time alerts, or personalized suggestions)
- **Insights & analytics** (with user consent) -- businesses could get anonymized demand forecasts or behavior patterns

---

## 5. Demo Conversation

Here’s a short example of what a basic planning flow looks like:

![Default Page](images/0.png)  
![Location Input](images/1.png)  
![Date Selection](images/2.png)  
![Budget Input](images/3.png)  
![Confirmation](images/4.png)

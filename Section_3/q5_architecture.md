# Q5 — AI Ad Personalization Engine

## Architecture

```
[User Behavior] [Purchase History] [Demographics]
                        |
                        v
                  [Data Collection]
                        |
                        v
         [User Profiler] → [Segmentation] → [LLM Ad Writer]
                        |
                        v
        [Instagram] [Google Ads] [TikTok] [Email]
                        |
                        v
              [Feedback - CTR, Conversions]
                        |
                        v
                  [Model Retraining]
```

## How It Works

User data is collected from three sources: browsing behavior, purchase history, and demographics.

This data goes into the AI engine which first builds a profile for each user, then groups users by interest and intent, then uses an LLM to generate personalized ad copy for each group.

Ads are delivered across Instagram, Google Ads, TikTok, and Email. Performance results like clicks and conversions feed back into the system to improve future ads.
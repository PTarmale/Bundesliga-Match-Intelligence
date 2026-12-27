erDiagram
    dim_league ||--o{ fact_match : contains
    dim_team ||--o{ fact_match : home_team
    dim_team ||--o{ fact_match : away_team
    dim_venue ||--o{ fact_match : hosted_at
    fact_match ||--o{ fact_goal : has
    dim_team ||--o{ elo_rating : receives
    dim_team ||--o{ sim_results : participates

    dim_league {
        int league_id PK
        string league_name
        string season
    }

    dim_team {
        int team_id PK
        string team_name
    }

    dim_venue {
        int venue_id PK
        string venue_name
    }

    fact_match {
        int match_id PK
        date match_date
        int home_team_id FK
        int away_team_id FK
        int home_score
        int away_score
    }

    fact_goal {
        int goal_id PK
        int match_id FK
        string scorer_name
        int goal_minute
    }

    elo_rating {
        int match_id
        int team_id
        float elo_rating
    }

    sim_results {
        int team_id
        float title_probability
        float average_points
    }
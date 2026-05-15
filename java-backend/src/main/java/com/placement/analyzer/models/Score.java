package com.placement.analyzer.models;

import lombok.Data;
import org.springframework.data.annotation.Id;
import org.springframework.data.mongodb.core.mapping.Document;
import java.time.LocalDateTime;

@Data
@Document(collection = "scores")
public class Score {
    @Id
    private String id;
    private String studentId;
    private Integer score;
    private LocalDateTime date = LocalDateTime.now();
}

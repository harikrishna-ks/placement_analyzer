package com.placement.analyzer.models;

import lombok.Data;
import org.springframework.data.annotation.Id;
import org.springframework.data.mongodb.core.mapping.Document;

@Data
@Document(collection = "questions")
public class Question {
    @Id
    private String id;
    private String question;
    private String op1;
    private String op2;
    private String op3;
    private String op4;
    private String answer;
}

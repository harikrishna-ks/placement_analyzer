package com.placement.analyzer.models;

import lombok.Data;
import org.springframework.data.annotation.Id;
import org.springframework.data.mongodb.core.mapping.Document;
import java.util.List;

@Data
@Document(collection = "companies")
public class Company {
    @Id
    private String id;
    private String name;
    private String industry;
    private String description;
    private Double eligibleCgpa;
    private String salaryPackage;
    private String eligibleBranches;
    private String preparationTips;
    private String interviewPattern;
    private String roundDetails;
    private String contactEmail;
    
    // We can embed interview questions directly in NoSQL
    private List<InterviewQuestion> interviewQuestions;

    @Data
    public static class InterviewQuestion {
        private Integer year;
        private String question;
        private String difficulty;
        private String link;
    }
}

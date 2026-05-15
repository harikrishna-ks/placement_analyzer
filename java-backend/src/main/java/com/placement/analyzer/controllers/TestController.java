package com.placement.analyzer.controllers;

import com.placement.analyzer.models.Question;
import com.placement.analyzer.models.Score;
import com.placement.analyzer.repositories.QuestionRepository;
import com.placement.analyzer.repositories.ScoreRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/test")
public class TestController {

    @Autowired
    private QuestionRepository questionRepository;

    @Autowired
    private ScoreRepository scoreRepository;

    @GetMapping("/questions")
    public List<Question> getQuestions() {
        return questionRepository.findAll();
    }

    @PostMapping("/submit")
    public ResponseEntity<?> submitTest(@RequestBody Map<String, Object> payload) {
        String studentId = (String) payload.get("studentId");
        Map<String, String> answers = (Map<String, String>) payload.get("answers");

        List<Question> allQuestions = questionRepository.findAll();
        int score = 0;

        for (Question q : allQuestions) {
            if (q.getAnswer().equals(answers.get(q.getId()))) {
                score++;
            }
        }

        Score newScore = new Score();
        newScore.setStudentId(studentId);
        newScore.setScore(score);
        scoreRepository.save(newScore);

        return ResponseEntity.ok(Map.of("message", "Test submitted successfully", "score", score));
    }
    
    @PostMapping("/init")
    public ResponseEntity<?> initQuestions() {
        if (questionRepository.count() == 0) {
            Question q1 = new Question();
            q1.setQuestion("What is the time complexity of binary search?");
            q1.setOp1("O(1)");
            q1.setOp2("O(n)");
            q1.setOp3("O(log n)");
            q1.setOp4("O(n^2)");
            q1.setAnswer("O(log n)");
            questionRepository.save(q1);

            Question q2 = new Question();
            q2.setQuestion("Which data structure uses LIFO?");
            q2.setOp1("Queue");
            q2.setOp2("Stack");
            q2.setOp3("Tree");
            q2.setOp4("Graph");
            q2.setAnswer("Stack");
            questionRepository.save(q2);
            
            return ResponseEntity.ok("Sample questions initialized");
        }
        return ResponseEntity.ok("Questions already exist");
    }
}

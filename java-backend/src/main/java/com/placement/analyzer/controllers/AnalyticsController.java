package com.placement.analyzer.controllers;

import com.placement.analyzer.models.Score;
import com.placement.analyzer.repositories.ScoreRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.HashMap;
import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/analytics")
public class AnalyticsController {

    @Autowired
    private ScoreRepository scoreRepository;

    @GetMapping("/{studentId}")
    public ResponseEntity<?> getAnalytics(@PathVariable String studentId) {
        List<Score> scores = scoreRepository.findByStudentIdOrderByDateDesc(studentId);
        
        if (scores.isEmpty()) {
            return ResponseEntity.ok(Map.of("totalTests", 0, "avgScore", 0, "scores", List.of()));
        }

        double sum = 0;
        int maxScore = 0;
        for (Score s : scores) {
            sum += s.getScore();
            if (s.getScore() > maxScore) {
                maxScore = s.getScore();
            }
        }
        
        Map<String, Object> response = new HashMap<>();
        response.put("totalTests", scores.size());
        response.put("avgScore", sum / scores.size());
        response.put("maxScore", maxScore);
        response.put("scores", scores);
        
        return ResponseEntity.ok(response);
    }
}

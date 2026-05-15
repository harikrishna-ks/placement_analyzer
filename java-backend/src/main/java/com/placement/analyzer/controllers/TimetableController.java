package com.placement.analyzer.controllers;

import com.placement.analyzer.models.TestTimetable;
import com.placement.analyzer.repositories.TimetableRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;
import java.util.List;

@RestController
@RequestMapping("/api/schedule")
public class TimetableController {

    @Autowired
    private TimetableRepository timetableRepository;

    @GetMapping("/tests")
    public List<TestTimetable> getTimetables() {
        return timetableRepository.findAll();
    }
    
    @PostMapping("/init")
    public String initSchedule() {
        if (timetableRepository.count() == 0) {
            TestTimetable t1 = new TestTimetable();
            t1.setTestName("Aptitude Round 1");
            t1.setTestDate("2026-06-01");
            t1.setStartTime("10:00 AM");
            t1.setEndTime("11:30 AM");
            t1.setDurationMinutes(90);
            t1.setTotalQuestions(30);
            t1.setDescription("Quantitative aptitude and reasoning");
            timetableRepository.save(t1);

            TestTimetable t2 = new TestTimetable();
            t2.setTestName("Technical Assessment");
            t2.setTestDate("2026-06-08");
            t2.setStartTime("02:00 PM");
            t2.setEndTime("04:00 PM");
            t2.setDurationMinutes(120);
            t2.setTotalQuestions(25);
            t2.setDescription("Core CS subjects and Coding");
            timetableRepository.save(t2);
            
            return "Timetables initialized";
        }
        return "Timetables exist";
    }
}

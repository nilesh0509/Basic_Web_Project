import os
from weasyprint import HTML

html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<style>
    @page {
        size: A4;
        margin: 20mm 15mm 20mm 15mm;
        @bottom-right {
            content: "Page " counter(page) " of " counter(pages);
            font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
            font-size: 8pt;
            color: #718096;
        }
    }
    
    * {
        box-sizing: border-box;
    }
    
    body {
        font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
        color: #2d3748;
        line-height: 1.5;
        font-size: 10.5pt;
        margin: 0;
        padding: 0;
        background-color: #ffffff;
    }
    
    /* Header Section styling */
    .header {
        border-bottom: 2px solid #2b6cb0;
        padding-bottom: 12px;
        margin-bottom: 20px;
    }
    
    .name {
        font-size: 24pt;
        font-weight: bold;
        color: #1a365d;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin: 0 0 8px 0;
    }
    
    .contact-table {
        width: 100%;
        border-collapse: collapse;
    }
    
    .contact-table td {
        padding: 2px 0;
        font-size: 9.5pt;
        color: #4a5568;
    }
    
    /* Section Layout */
    .section-title {
        font-size: 13pt;
        font-weight: bold;
        color: #1a365d;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-top: 22px;
        margin-bottom: 10px;
        border-left: 4px solid #2b6cb0;
        padding-left: 8px;
        page-break-after: avoid;
    }
    
    .objective-text {
        text-align: justify;
        color: #2d3748;
    }
    
    /* Job and Education entries */
    .entry {
        margin-bottom: 14px;
        page-break-inside: avoid;
    }
    
    .entry-table {
        width: 100%;
        border-collapse: collapse;
        margin-bottom: 4px;
    }
    
    .entry-title {
        font-weight: bold;
        color: #2d3748;
        font-size: 11pt;
        text-align: left;
    }
    
    .entry-aside {
        text-align: right;
        font-weight: bold;
        color: #4a5568;
        font-size: 10pt;
        width: 30%;
    }
    
    .entry-subtitle {
        font-style: italic;
        color: #4a5568;
        margin-bottom: 6px;
        font-size: 10pt;
    }
    
    /* Lists inside entries */
    .bullet-list {
        margin: 0;
        padding-left: 18px;
        color: #2d3748;
    }
    
    .bullet-list li {
        margin-bottom: 4px;
        text-align: justify;
    }
    
    /* Skills Grid using Table layout for WeasyPrint compatibility */
    .skills-table {
        width: 100%;
        border-collapse: collapse;
        margin-top: 4px;
    }
    
    .skills-table td {
        width: 50%;
        padding: 4px 10px 4px 0;
        vertical-align: top;
    }
    
    .skill-item {
        position: relative;
        padding-left: 14px;
    }
    
    .skill-item::before {
        content: "•";
        color: #2b6cb0;
        font-weight: bold;
        font-size: 12pt;
        position: absolute;
        left: 0;
        top: -2px;
    }
    
    /* Personal Info Grid */
    .info-table {
        width: 100%;
        border-collapse: collapse;
        margin-top: 4px;
    }
    
    .info-table td {
        padding: 5px 0;
        font-size: 10pt;
    }
    
    .info-label {
        font-weight: bold;
        color: #4a5568;
        width: 25%;
    }
    
    .info-value {
        color: #2d3748;
        width: 75%;
    }
    
    /* Declaration */
    .declaration {
        margin-top: 25px;
        text-align: justify;
        page-break-inside: avoid;
    }
    
    .sign-table {
        width: 100%;
        border-collapse: collapse;
        margin-top: 40px;
    }
    
    .sign-table td {
        width: 50%;
        font-size: 10pt;
    }
    
</style>
<title>Raksha Kumari - Resume</title>
</head>
<body>

    <div class="header">
        <h1 class="name">Raksha Kumari</h1>
        <table class="contact-table">
            <tr>
                <td style="text-align: left;"><strong>Email:</strong> rakshakumari034@gmail.com</td>
                <td style="text-align: right;"><strong>Mobile:</strong> +91 8375947879</td>
            </tr>
            <tr>
                <td colspan="2" style="text-align: left; padding-top: 4px;">
                    <strong>Address:</strong> H. No. 111B, Asthal Colony, Bawana, Delhi – 110039
                </td>
            </tr>
        </table>
    </div>

    <div class="section-title">Career Objective</div>
    <p class="objective-text">
        Dedicated, enthusiastic, and patient Primary School Teacher with 3 years of hands-on experience fostering positive learning environments for children across Classes 1st to 5th. Skilled in creative lesson planning, proactive classroom management, and leveraging strong communication abilities to encourage students' foundational academic growth and emotional development. Seeking a rewarding teaching position in a reputable educational institution to contribute proven instructional competency and a deep commitment to student success.
    </p>

    <div class="section-title">Professional Experience</div>
    <div class="entry">
        <table class="entry-table">
            <tr>
                <td class="entry-title">LITTLE STAR PUBLIC SCHOOL</td>
                <td class="entry-aside">2023 – 2026</td>
            </tr>
        </table>
        <div class="entry-subtitle">Primary Teacher (Classes 1st to 5th)</div>
        <ul class="bullet-list">
            <li>Instructed primary grade students across core academic subjects, ensuring standard-aligned conceptual clarity and engagement.</li>
            <li>Formulated and executed structured, interactive lesson plans tailored to accommodate diverse early-childhood learning styles.</li>
            <li>Maintained an organized, positive, and disciplined classroom ecosystem conducive to cooperative peer learning.</li>
            <li>Organized and facilitated co-curricular activities, enhancing students’ creative self-expression and interpersonal skills.</li>
            <li>Monitored individual student milestones, providing continuous qualitative feedback to parents during performance assessments.</li>
        </ul>
    </div>

    <div class="section-title">Education</div>
    
    <div class="entry">
        <table class="entry-table">
            <tr>
                <td class="entry-title">University of Delhi (DU SOL)</td>
                <td class="entry-aside">Expected Completion: 2026</td>
            </tr>
        </table>
        <div class="entry-subtitle">Bachelor of Commerce (B.Com) &mdash; Current CGPA: 6.8 / 10</div>
    </div>

    <div class="entry">
        <table class="entry-table">
            <tr>
                <td class="entry-title">RSGSKV Bawana (CBSE)</td>
                <td class="entry-aside">2023</td>
            </tr>
        </table>
        <div class="entry-subtitle">Higher Secondary Certificate (Class XII) &mdash; Score: 60%</div>
    </div>

    <div class="entry">
        <table class="entry-table">
            <tr>
                <td class="entry-title">RSGSKV Bawana (CBSE)</td>
                <td class="entry-aside">2021</td>
            </tr>
        </table>
        <div class="entry-subtitle">Secondary School Certificate (Class X) &mdash; Score: 65%</div>
    </div>

    <div class="section-title">Core Skills & Competencies</div>
    <table class="skills-table">
        <tr>
            <td><div class="skill-item">Classroom Management & Discipline</div></td>
            <td><div class="skill-item">Interactive Lesson Planning</div></td>
        </tr>
        <tr>
            <td><div class="skill-item">Student Engagement & Motivation</div></td>
            <td><div class="skill-item">Early Childhood Emotional Support</div></td>
        </tr>
        <tr>
            <td><div class="skill-item">Effective Verbal & Written Communication</div></td>
            <td><div class="skill-item">Time Management & Organization</div></td>
        </tr>
        <tr>
            <td><div class="skill-item">Basic Computer Knowledge & Ed-Tech Tools</div></td>
            <td><div class="skill-item">Parent-Teacher Relations</div></td>
        </tr>
    </table>

    <div class="section-title">Personal Profile</div>
    <table class="info-table">
        <tr>
            <td class="info-label">Father's Name</td>
            <td class="info-value">: Shri Ranjeet Kumar</td>
        </tr>
        <tr>
            <td class="info-label">Mother's Name</td>
            <td class="info-value">: Smt. Bulbul Devi</td>
        </tr>
        <tr>
            <td class="info-label">Date of Birth</td>
            <td class="info-value">: October 24, 2005</td>
        </tr>
        <tr>
            <td class="info-label">Languages Known</td>
            <td class="info-value">: Hindi & English</td>
        </tr>
        <tr>
            <td class="info-label">Hobby / Interest</td>
            <td class="info-value">: Academic Coaching & Teaching Innovation</td>
        </tr>
    </table>

    <div class="declaration">
        <p><strong>Declaration:</strong> I hereby declare that all the information provided above is authentic, accurate, and correct to the best of my knowledge and belief.</p>
        
        <table class="sign-table">
            <tr>
                <td style="text-align: left; vertical-align: bottom;">
                    <strong>Date:</strong> ____________________<br><br>
                    <strong>Place:</strong> ____________________
                </td>
                <td style="text-align: right; vertical-align: bottom; font-weight: bold;">
                    <br><br>
                    (RAKSHA KUMARI)
                </td>
            </tr>
        </table>
    </div>

</body>
</html>
"""

with open("Raksha_Kumari_Resume.html", "w", encoding="utf-8") as f:
    f.write(html_content)

HTML("Raksha_Kumari_Resume.html").write_pdf("Raksha_Kumari_Resume.pdf")
print("PDF successfully generated.")
#!/usr/bin/env python3
"""
Cloud Computing Full Notes Generator (MSBTE Style)
Prepared by: Vaishnavi Deshmukh
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.pdfgen import canvas
from reportlab.graphics.shapes import Drawing, Rect, String, Circle, Line
from reportlab.graphics import renderPDF
import io

class CloudNotesGenerator:
    def __init__(self, filename):
        self.filename = filename
        self.doc = SimpleDocTemplate(filename, pagesize=A4,
                                     rightMargin=72, leftMargin=72,
                                     topMargin=72, bottomMargin=18)
        self.story = []
        self.styles = getSampleStyleSheet()
        self.setup_custom_styles()

    def setup_custom_styles(self):
        """Create custom styles for the document"""
        # Title style
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#1E3A8A'),
            spaceAfter=30,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        ))

        # Author style
        self.styles.add(ParagraphStyle(
            name='Author',
            parent=self.styles['Normal'],
            fontSize=14,
            textColor=colors.HexColor('#2563EB'),
            spaceAfter=20,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        ))

        # Unit heading style (Blue)
        self.styles.add(ParagraphStyle(
            name='UnitHeading',
            parent=self.styles['Heading1'],
            fontSize=18,
            textColor=colors.HexColor('#2563EB'),
            spaceAfter=12,
            spaceBefore=12,
            fontName='Helvetica-Bold',
            alignment=TA_LEFT
        ))

        # Subheading style (Dark Navy)
        self.styles.add(ParagraphStyle(
            name='SubHeading',
            parent=self.styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#1E3A8A'),
            spaceAfter=10,
            spaceBefore=10,
            fontName='Helvetica-Bold'
        ))

        # Body text style
        self.styles.add(ParagraphStyle(
            name='CustomBody',
            parent=self.styles['Normal'],
            fontSize=11,
            textColor=colors.black,
            spaceAfter=8,
            alignment=TA_JUSTIFY,
            leading=14
        ))

        # Bullet style
        self.styles.add(ParagraphStyle(
            name='BulletText',
            parent=self.styles['Normal'],
            fontSize=11,
            textColor=colors.black,
            spaceAfter=6,
            leftIndent=20,
            bulletIndent=10
        ))

        # Definition style
        self.styles.add(ParagraphStyle(
            name='CustomDefinition',
            parent=self.styles['Normal'],
            fontSize=11,
            textColor=colors.HexColor('#DC2626'),
            spaceAfter=10,
            fontName='Helvetica-Bold'
        ))

    def add_title_page(self):
        """Add title page with document title and author"""
        self.story.append(Spacer(1, 2*inch))

        title = Paragraph("CLOUD COMPUTING<br/>FULL NOTES<br/>(MSBTE STYLE)",
                         self.styles['CustomTitle'])
        self.story.append(title)
        self.story.append(Spacer(1, 0.5*inch))

        author = Paragraph("Prepared by:<br/>Vaishnavi Deshmukh",
                          self.styles['Author'])
        self.story.append(author)
        self.story.append(PageBreak())

    def create_cloud_diagram(self):
        """Create a simple cloud computing architecture diagram"""
        d = Drawing(400, 250)

        # Cloud shape (simplified as rounded rectangle)
        d.add(Rect(100, 150, 200, 80, rx=20, ry=20,
                  fillColor=colors.HexColor('#DBEAFE'),
                  strokeColor=colors.HexColor('#2563EB'),
                  strokeWidth=2))
        d.add(String(200, 185, 'CLOUD', textAnchor='middle',
                    fontSize=16, fillColor=colors.HexColor('#1E3A8A')))

        # User devices
        d.add(Circle(80, 80, 20, fillColor=colors.HexColor('#FEF3C7'),
                    strokeColor=colors.HexColor('#F59E0B'), strokeWidth=2))
        d.add(String(80, 75, 'User', textAnchor='middle', fontSize=10))

        d.add(Rect(170, 60, 40, 40, fillColor=colors.HexColor('#FEE2E2'),
                  strokeColor=colors.HexColor('#DC2626'), strokeWidth=2))
        d.add(String(190, 75, 'PC', textAnchor='middle', fontSize=10))

        d.add(Rect(270, 60, 40, 40, fillColor=colors.HexColor('#DCFCE7'),
                  strokeColor=colors.HexColor('#16A34A'), strokeWidth=2))
        d.add(String(290, 75, 'Mobile', textAnchor='middle', fontSize=8))

        # Connection lines
        d.add(Line(80, 100, 150, 150, strokeColor=colors.HexColor('#6B7280')))
        d.add(Line(190, 100, 200, 150, strokeColor=colors.HexColor('#6B7280')))
        d.add(Line(290, 100, 250, 150, strokeColor=colors.HexColor('#6B7280')))

        d.add(String(200, 40, 'Cloud Computing Architecture',
                    textAnchor='middle', fontSize=12,
                    fillColor=colors.HexColor('#1E3A8A')))

        return d

    def create_service_model_diagram(self):
        """Create IaaS, PaaS, SaaS diagram"""
        d = Drawing(400, 280)

        # Three layers
        layers = [
            {'y': 200, 'name': 'SaaS', 'color': '#DBEAFE', 'border': '#2563EB'},
            {'y': 140, 'name': 'PaaS', 'color': '#FEF3C7', 'border': '#F59E0B'},
            {'y': 80, 'name': 'IaaS', 'color': '#FEE2E2', 'border': '#DC2626'}
        ]

        for layer in layers:
            d.add(Rect(100, layer['y'], 200, 50,
                      fillColor=colors.HexColor(layer['color']),
                      strokeColor=colors.HexColor(layer['border']),
                      strokeWidth=2))
            d.add(String(200, layer['y'] + 25, layer['name'],
                        textAnchor='middle', fontSize=16,
                        fillColor=colors.HexColor('#1E3A8A')))

        d.add(String(200, 50, 'Cloud Service Models',
                    textAnchor='middle', fontSize=12,
                    fillColor=colors.HexColor('#1E3A8A')))

        return d

    def create_virtualization_diagram(self):
        """Create virtualization architecture diagram"""
        d = Drawing(400, 300)

        # Hardware layer
        d.add(Rect(50, 20, 300, 40, fillColor=colors.HexColor('#9CA3AF'),
                  strokeColor=colors.black, strokeWidth=2))
        d.add(String(200, 35, 'Physical Hardware', textAnchor='middle',
                    fontSize=12, fillColor=colors.white))

        # Hypervisor layer
        d.add(Rect(50, 70, 300, 30, fillColor=colors.HexColor('#F59E0B'),
                  strokeColor=colors.black, strokeWidth=2))
        d.add(String(200, 82, 'Hypervisor', textAnchor='middle',
                    fontSize=12, fillColor=colors.white))

        # Virtual Machines
        vm_positions = [70, 160, 250]
        for i, x in enumerate(vm_positions):
            d.add(Rect(x, 120, 70, 100, fillColor=colors.HexColor('#DBEAFE'),
                      strokeColor=colors.HexColor('#2563EB'), strokeWidth=2))
            d.add(String(x+35, 200, f'VM {i+1}', textAnchor='middle', fontSize=10))
            d.add(String(x+35, 180, 'Guest OS', textAnchor='middle', fontSize=8))
            d.add(String(x+35, 160, 'Apps', textAnchor='middle', fontSize=8))

        d.add(String(200, 250, 'Virtualization Architecture',
                    textAnchor='middle', fontSize=12,
                    fillColor=colors.HexColor('#1E3A8A')))

        return d

    def create_deployment_model_diagram(self):
        """Create deployment models diagram"""
        d = Drawing(400, 250)

        models = [
            {'x': 50, 'y': 150, 'name': 'Public\nCloud', 'color': '#DBEAFE'},
            {'x': 150, 'y': 150, 'name': 'Private\nCloud', 'color': '#FEE2E2'},
            {'x': 250, 'y': 150, 'name': 'Hybrid\nCloud', 'color': '#DCFCE7'},
            {'x': 150, 'y': 50, 'name': 'Community\nCloud', 'color': '#FEF3C7'}
        ]

        for model in models:
            d.add(Circle(model['x'], model['y'], 40,
                        fillColor=colors.HexColor(model['color']),
                        strokeColor=colors.HexColor('#1E3A8A'),
                        strokeWidth=2))
            lines = model['name'].split('\n')
            for i, line in enumerate(lines):
                d.add(String(model['x'], model['y'] - 5 + (len(lines)-1-i)*10,
                            line, textAnchor='middle', fontSize=10))

        d.add(String(200, 220, 'Cloud Deployment Models',
                    textAnchor='middle', fontSize=12,
                    fillColor=colors.HexColor('#1E3A8A')))

        return d

    def add_unit_1(self):
        """Add Unit 1: Introduction to Cloud Computing"""
        self.story.append(Paragraph("UNIT 1 – INTRODUCTION TO CLOUD COMPUTING",
                                   self.styles['UnitHeading']))
        self.story.append(Spacer(1, 0.2*inch))

        # Definition
        self.story.append(Paragraph("<u><b>Definition:</b></u>",
                                   self.styles['CustomDefinition']))
        self.story.append(Paragraph(
            "Cloud Computing is the delivery of computing services like servers, storage, "
            "databases, networking, software, and analytics over the Internet (the cloud). "
            "It allows users to access technology resources on-demand without managing "
            "physical infrastructure.",
            self.styles['CustomBody']))
        self.story.append(Spacer(1, 0.15*inch))

        # Key Characteristics
        self.story.append(Paragraph("Key Characteristics:", self.styles['SubHeading']))

        characteristics = [
            "<b>On-Demand Self-Service:</b> Users can access computing resources automatically without human interaction",
            "<b>Broad Network Access:</b> Services are available over the network through standard devices",
            "<b>Resource Pooling:</b> Provider's resources are pooled to serve multiple users using multi-tenant model",
            "<b>Rapid Elasticity:</b> Resources can be quickly scaled up or down based on demand",
            "<b>Measured Service:</b> Resource usage is monitored, controlled, and reported (pay-per-use)"
        ]

        for char in characteristics:
            self.story.append(Paragraph(f"• {char}", self.styles['BulletText']))

        self.story.append(Spacer(1, 0.15*inch))

        # Advantages
        self.story.append(Paragraph("Advantages of Cloud Computing:",
                                   self.styles['SubHeading']))

        advantages = [
            "<b>Cost Savings:</b> No need to buy expensive hardware or maintain data centers",
            "<b>Scalability:</b> Easy to scale resources up or down as needed",
            "<b>Speed & Performance:</b> Fast deployment of resources in minutes",
            "<b>Reliability:</b> Data backup, disaster recovery, and business continuity are easier",
            "<b>Global Access:</b> Access data and applications from anywhere with internet",
            "<b>Automatic Updates:</b> Software and security updates are handled by provider",
            "<b>Collaboration:</b> Multiple users can work on same data simultaneously"
        ]

        for adv in advantages:
            self.story.append(Paragraph(f"• {adv}", self.styles['BulletText']))

        self.story.append(Spacer(1, 0.15*inch))

        # Disadvantages
        self.story.append(Paragraph("Disadvantages of Cloud Computing:",
                                   self.styles['SubHeading']))

        disadvantages = [
            "<b>Internet Dependency:</b> Requires constant internet connection",
            "<b>Security Concerns:</b> Data is stored on third-party servers",
            "<b>Limited Control:</b> Less control over infrastructure and resources",
            "<b>Downtime:</b> Service may be unavailable during provider's maintenance",
            "<b>Vendor Lock-in:</b> Difficult to migrate from one provider to another",
            "<b>Privacy Issues:</b> Sensitive data may be exposed to cloud provider"
        ]

        for dis in disadvantages:
            self.story.append(Paragraph(f"• {dis}", self.styles['BulletText']))

        self.story.append(Spacer(1, 0.2*inch))

        # Examples and Applications
        self.story.append(Paragraph("Examples and Applications:",
                                   self.styles['SubHeading']))

        examples = [
            "<b>Google Drive:</b> Cloud storage service",
            "<b>Microsoft Office 365:</b> Cloud-based office applications",
            "<b>Netflix:</b> Video streaming service",
            "<b>Dropbox:</b> File storage and sharing",
            "<b>AWS, Azure, Google Cloud:</b> Cloud infrastructure providers",
            "<b>Salesforce:</b> Customer relationship management (CRM)"
        ]

        for ex in examples:
            self.story.append(Paragraph(f"• {ex}", self.styles['BulletText']))

        self.story.append(Spacer(1, 0.2*inch))

        # Diagram
        self.story.append(Paragraph("Cloud Computing Architecture Diagram:",
                                   self.styles['SubHeading']))
        diagram = self.create_cloud_diagram()
        self.story.append(diagram)

        self.story.append(PageBreak())

    def add_unit_2(self):
        """Add Unit 2: Cloud Models"""
        self.story.append(Paragraph("UNIT 2 – CLOUD MODELS",
                                   self.styles['UnitHeading']))
        self.story.append(Spacer(1, 0.2*inch))

        # Service Models
        self.story.append(Paragraph("A. Cloud Service Models:",
                                   self.styles['SubHeading']))
        self.story.append(Spacer(1, 0.1*inch))

        # IaaS
        self.story.append(Paragraph("<b>1. IaaS (Infrastructure as a Service):</b>",
                                   self.styles['CustomDefinition']))
        self.story.append(Paragraph(
            "<u><b>Definition:</b></u> IaaS provides virtualized computing resources over the internet. "
            "Users rent IT infrastructure like servers, virtual machines, storage, and networks on pay-per-use basis.",
            self.styles['CustomBody']))

        self.story.append(Paragraph("<b>Features:</b>", self.styles['CustomBody']))
        iaas_features = [
            "Provides virtual machines, storage, and networking",
            "User has control over operating system and applications",
            "Highly scalable and flexible",
            "No hardware maintenance required"
        ]
        for feat in iaas_features:
            self.story.append(Paragraph(f"• {feat}", self.styles['BulletText']))

        self.story.append(Paragraph("<b>Examples:</b> Amazon EC2, Microsoft Azure VM, Google Compute Engine",
                                   self.styles['CustomBody']))
        self.story.append(Spacer(1, 0.1*inch))

        # PaaS
        self.story.append(Paragraph("<b>2. PaaS (Platform as a Service):</b>",
                                   self.styles['CustomDefinition']))
        self.story.append(Paragraph(
            "<u><b>Definition:</b></u> PaaS provides a platform for developers to build, test, and deploy "
            "applications without worrying about underlying infrastructure.",
            self.styles['CustomBody']))

        self.story.append(Paragraph("<b>Features:</b>", self.styles['CustomBody']))
        paas_features = [
            "Provides development tools, database, and middleware",
            "Developers focus only on application code",
            "Built-in security and backup",
            "Supports multiple programming languages"
        ]
        for feat in paas_features:
            self.story.append(Paragraph(f"• {feat}", self.styles['BulletText']))

        self.story.append(Paragraph("<b>Examples:</b> Google App Engine, Microsoft Azure App Service, Heroku",
                                   self.styles['CustomBody']))
        self.story.append(Spacer(1, 0.1*inch))

        # SaaS
        self.story.append(Paragraph("<b>3. SaaS (Software as a Service):</b>",
                                   self.styles['CustomDefinition']))
        self.story.append(Paragraph(
            "<u><b>Definition:</b></u> SaaS delivers software applications over the internet. "
            "Users access applications through web browser without installation.",
            self.styles['CustomBody']))

        self.story.append(Paragraph("<b>Features:</b>", self.styles['CustomBody']))
        saas_features = [
            "No installation required, accessed via browser",
            "Automatic updates and maintenance",
            "Subscription-based pricing",
            "Accessible from any device with internet"
        ]
        for feat in saas_features:
            self.story.append(Paragraph(f"• {feat}", self.styles['BulletText']))

        self.story.append(Paragraph("<b>Examples:</b> Gmail, Microsoft Office 365, Salesforce, Zoom",
                                   self.styles['CustomBody']))
        self.story.append(Spacer(1, 0.2*inch))

        # Service Model Diagram
        self.story.append(Paragraph("Service Models Diagram:",
                                   self.styles['SubHeading']))
        diagram = self.create_service_model_diagram()
        self.story.append(diagram)
        self.story.append(Spacer(1, 0.2*inch))

        # Deployment Models
        self.story.append(Paragraph("B. Cloud Deployment Models:",
                                   self.styles['SubHeading']))
        self.story.append(Spacer(1, 0.1*inch))

        # Public Cloud
        self.story.append(Paragraph("<b>1. Public Cloud:</b>",
                                   self.styles['CustomDefinition']))
        self.story.append(Paragraph(
            "<u><b>Definition:</b></u> Cloud infrastructure is owned and operated by third-party provider "
            "and shared by multiple organizations over the internet.",
            self.styles['CustomBody']))

        self.story.append(Paragraph("<b>Advantages:</b>", self.styles['CustomBody']))
        public_adv = [
            "Cost-effective (pay-as-you-go)",
            "No maintenance required",
            "Highly scalable",
            "Reliable with high availability"
        ]
        for adv in public_adv:
            self.story.append(Paragraph(f"• {adv}", self.styles['BulletText']))

        self.story.append(Paragraph("<b>Disadvantages:</b>", self.styles['CustomBody']))
        public_dis = [
            "Security concerns due to shared resources",
            "Less control over data and infrastructure",
            "Internet dependency"
        ]
        for dis in public_dis:
            self.story.append(Paragraph(f"• {dis}", self.styles['BulletText']))

        self.story.append(Paragraph("<b>Examples:</b> AWS, Microsoft Azure, Google Cloud",
                                   self.styles['CustomBody']))
        self.story.append(Spacer(1, 0.1*inch))

        # Private Cloud
        self.story.append(Paragraph("<b>2. Private Cloud:</b>",
                                   self.styles['CustomDefinition']))
        self.story.append(Paragraph(
            "<u><b>Definition:</b></u> Cloud infrastructure is used exclusively by a single organization. "
            "It can be hosted on-premises or by a third-party provider.",
            self.styles['CustomBody']))

        self.story.append(Paragraph("<b>Advantages:</b>", self.styles['CustomBody']))
        private_adv = [
            "Better security and privacy",
            "Full control over resources",
            "Customizable to organization's needs",
            "Compliance with regulations"
        ]
        for adv in private_adv:
            self.story.append(Paragraph(f"• {adv}", self.styles['BulletText']))

        self.story.append(Paragraph("<b>Disadvantages:</b>", self.styles['CustomBody']))
        private_dis = [
            "Expensive to setup and maintain",
            "Limited scalability",
            "Requires IT expertise"
        ]
        for dis in private_dis:
            self.story.append(Paragraph(f"• {dis}", self.styles['BulletText']))

        self.story.append(Paragraph("<b>Examples:</b> VMware vCloud, OpenStack",
                                   self.styles['CustomBody']))
        self.story.append(Spacer(1, 0.1*inch))

        # Hybrid Cloud
        self.story.append(Paragraph("<b>3. Hybrid Cloud:</b>",
                                   self.styles['CustomDefinition']))
        self.story.append(Paragraph(
            "<u><b>Definition:</b></u> Combination of public and private clouds. "
            "Data and applications can move between them.",
            self.styles['CustomBody']))

        self.story.append(Paragraph("<b>Advantages:</b>", self.styles['CustomBody']))
        hybrid_adv = [
            "Flexibility to choose where to run workloads",
            "Cost optimization",
            "Better security for sensitive data",
            "Scalability of public cloud with control of private"
        ]
        for adv in hybrid_adv:
            self.story.append(Paragraph(f"• {adv}", self.styles['BulletText']))

        self.story.append(Paragraph("<b>Examples:</b> Azure Arc, AWS Outposts",
                                   self.styles['CustomBody']))
        self.story.append(Spacer(1, 0.1*inch))

        # Community Cloud
        self.story.append(Paragraph("<b>4. Community Cloud:</b>",
                                   self.styles['CustomDefinition']))
        self.story.append(Paragraph(
            "<u><b>Definition:</b></u> Cloud infrastructure shared by several organizations "
            "with common concerns (security, compliance, etc.).",
            self.styles['CustomBody']))

        self.story.append(Paragraph("<b>Examples:</b> Government clouds, Healthcare clouds",
                                   self.styles['CustomBody']))
        self.story.append(Spacer(1, 0.2*inch))

        # Deployment Model Diagram
        self.story.append(Paragraph("Deployment Models Diagram:",
                                   self.styles['SubHeading']))
        diagram = self.create_deployment_model_diagram()
        self.story.append(diagram)

        self.story.append(PageBreak())

    def add_unit_3(self):
        """Add Unit 3: Virtualization"""
        self.story.append(Paragraph("UNIT 3 – VIRTUALIZATION",
                                   self.styles['UnitHeading']))
        self.story.append(Spacer(1, 0.2*inch))

        # Definition
        self.story.append(Paragraph("<u><b>Definition:</b></u>",
                                   self.styles['CustomDefinition']))
        self.story.append(Paragraph(
            "Virtualization is the technology that allows creation of virtual versions of "
            "computing resources like servers, storage, networks, and operating systems. "
            "It enables multiple virtual machines (VMs) to run on a single physical machine.",
            self.styles['CustomBody']))
        self.story.append(Spacer(1, 0.15*inch))

        # Key Components
        self.story.append(Paragraph("Key Components:", self.styles['SubHeading']))

        components = [
            "<b>Host Machine:</b> The physical computer running virtualization software",
            "<b>Guest Machine:</b> Virtual machine running on host",
            "<b>Hypervisor:</b> Software layer that manages virtual machines",
            "<b>Virtual Machine (VM):</b> Isolated environment that acts like separate computer"
        ]

        for comp in components:
            self.story.append(Paragraph(f"• {comp}", self.styles['BulletText']))

        self.story.append(Spacer(1, 0.15*inch))

        # Hypervisor
        self.story.append(Paragraph("What is Hypervisor?", self.styles['SubHeading']))
        self.story.append(Paragraph(
            "<u><b>Definition:</b></u> A hypervisor, also called Virtual Machine Monitor (VMM), "
            "is software that creates and manages virtual machines. It sits between hardware "
            "and virtual machines.",
            self.styles['CustomBody']))
        self.story.append(Spacer(1, 0.1*inch))

        # Types of Hypervisors
        self.story.append(Paragraph("<b>Types of Hypervisors:</b>",
                                   self.styles['SubHeading']))

        self.story.append(Paragraph("<b>1. Type 1 Hypervisor (Bare Metal):</b>",
                                   self.styles['CustomDefinition']))
        self.story.append(Paragraph(
            "Runs directly on physical hardware without host operating system.",
            self.styles['CustomBody']))

        type1_features = [
            "Better performance and efficiency",
            "More secure and stable",
            "Used in enterprise environments",
            "<b>Examples:</b> VMware ESXi, Microsoft Hyper-V, Xen"
        ]
        for feat in type1_features:
            self.story.append(Paragraph(f"• {feat}", self.styles['BulletText']))

        self.story.append(Spacer(1, 0.1*inch))

        self.story.append(Paragraph("<b>2. Type 2 Hypervisor (Hosted):</b>",
                                   self.styles['CustomDefinition']))
        self.story.append(Paragraph(
            "Runs on top of host operating system like regular software.",
            self.styles['CustomBody']))

        type2_features = [
            "Easy to install and use",
            "Good for testing and development",
            "Lower performance than Type 1",
            "<b>Examples:</b> VMware Workstation, Oracle VirtualBox, Parallels Desktop"
        ]
        for feat in type2_features:
            self.story.append(Paragraph(f"• {feat}", self.styles['BulletText']))

        self.story.append(Spacer(1, 0.15*inch))

        # Types of Virtualization
        self.story.append(Paragraph("Types of Virtualization:",
                                   self.styles['SubHeading']))

        virt_types = [
            "<b>Server Virtualization:</b> Multiple virtual servers on one physical server",
            "<b>Storage Virtualization:</b> Pooling physical storage into virtual storage",
            "<b>Network Virtualization:</b> Creating virtual networks independent of hardware",
            "<b>Desktop Virtualization:</b> Running desktop OS in virtual environment",
            "<b>Application Virtualization:</b> Running apps without installing them"
        ]

        for vtype in virt_types:
            self.story.append(Paragraph(f"• {vtype}", self.styles['BulletText']))

        self.story.append(Spacer(1, 0.15*inch))

        # Benefits
        self.story.append(Paragraph("Benefits of Virtualization:",
                                   self.styles['SubHeading']))

        benefits = [
            "<b>Cost Savings:</b> Less hardware needed, reduced power and cooling costs",
            "<b>Resource Optimization:</b> Better utilization of physical resources",
            "<b>Isolation:</b> Each VM is isolated, failure in one doesn't affect others",
            "<b>Easy Backup & Recovery:</b> VMs can be easily backed up and restored",
            "<b>Scalability:</b> Quick deployment of new virtual machines",
            "<b>Testing Environment:</b> Safe environment for testing without affecting production",
            "<b>Legacy Support:</b> Run old applications on modern hardware"
        ]

        for ben in benefits:
            self.story.append(Paragraph(f"• {ben}", self.styles['BulletText']))

        self.story.append(Spacer(1, 0.15*inch))

        # VM vs Container
        self.story.append(Paragraph("Virtual Machine (VM) vs Container:",
                                   self.styles['SubHeading']))

        # Create comparison table
        table_data = [
            ['<b>Feature</b>', '<b>Virtual Machine</b>', '<b>Container</b>'],
            ['OS', 'Each VM has own OS', 'Share host OS kernel'],
            ['Size', 'Large (GBs)', 'Small (MBs)'],
            ['Boot Time', 'Minutes', 'Seconds'],
            ['Isolation', 'Complete isolation', 'Process-level isolation'],
            ['Performance', 'Lower (overhead)', 'Better (lightweight)'],
            ['Use Case', 'Running different OS', 'Microservices, apps'],
            ['Examples', 'VMware, VirtualBox', 'Docker, Kubernetes']
        ]

        table = Table(table_data, colWidths=[1.5*inch, 2*inch, 2*inch])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2563EB')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#F3F4F6')),
            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#1E3A8A')),
            ('FONTSIZE', (0, 1), (-1, -1), 9),
            ('TOPPADDING', (0, 1), (-1, -1), 8),
            ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
        ]))

        self.story.append(table)
        self.story.append(Spacer(1, 0.2*inch))

        # Diagram
        self.story.append(Paragraph("Virtualization Architecture Diagram:",
                                   self.styles['SubHeading']))
        diagram = self.create_virtualization_diagram()
        self.story.append(diagram)

        self.story.append(PageBreak())

    def add_unit_4(self):
        """Add Unit 4: Cloud Architecture and Security"""
        self.story.append(Paragraph("UNIT 4 – CLOUD ARCHITECTURE AND SECURITY",
                                   self.styles['UnitHeading']))
        self.story.append(Spacer(1, 0.2*inch))

        # Cloud Architecture
        self.story.append(Paragraph("A. Cloud Architecture:", self.styles['SubHeading']))
        self.story.append(Paragraph(
            "<u><b>Definition:</b></u> Cloud architecture refers to the components and subcomponents "
            "required for cloud computing. It includes front-end platform, back-end platform, "
            "cloud-based delivery, and network.",
            self.styles['CustomBody']))
        self.story.append(Spacer(1, 0.1*inch))

        # Architecture Layers
        self.story.append(Paragraph("<b>Layers of Cloud Architecture:</b>",
                                   self.styles['SubHeading']))

        self.story.append(Paragraph("<b>1. Front End (Client Side):</b>",
                                   self.styles['CustomDefinition']))
        front_end = [
            "User interface and applications",
            "Web browsers, mobile apps, thin clients",
            "Devices used by end users to access cloud services"
        ]
        for item in front_end:
            self.story.append(Paragraph(f"• {item}", self.styles['BulletText']))

        self.story.append(Spacer(1, 0.1*inch))

        self.story.append(Paragraph("<b>2. Back End (Server Side):</b>",
                                   self.styles['CustomDefinition']))
        back_end = [
            "Cloud provider's resources and infrastructure",
            "Servers, storage, databases",
            "Virtual machines and data storage",
            "Application middleware and runtime"
        ]
        for item in back_end:
            self.story.append(Paragraph(f"• {item}", self.styles['BulletText']))

        self.story.append(Spacer(1, 0.1*inch))

        self.story.append(Paragraph("<b>3. Network (Communication Layer):</b>",
                                   self.styles['CustomDefinition']))
        network = [
            "Internet connection linking front-end and back-end",
            "Protocols and communication standards",
            "APIs for service interaction"
        ]
        for item in network:
            self.story.append(Paragraph(f"• {item}", self.styles['BulletText']))

        self.story.append(Spacer(1, 0.15*inch))

        # Cloud Security
        self.story.append(Paragraph("B. Cloud Security:", self.styles['SubHeading']))
        self.story.append(Paragraph(
            "Cloud security refers to set of policies, technologies, and controls deployed "
            "to protect data, applications, and infrastructure in cloud computing.",
            self.styles['CustomBody']))
        self.story.append(Spacer(1, 0.1*inch))

        # Security Issues
        self.story.append(Paragraph("Major Security Issues in Cloud:",
                                   self.styles['SubHeading']))

        security_issues = [
            "<b>Data Breaches:</b> Unauthorized access to sensitive data",
            "<b>Data Loss:</b> Accidental deletion or loss due to disasters",
            "<b>Account Hijacking:</b> Stolen credentials leading to unauthorized access",
            "<b>Insecure APIs:</b> Weak interfaces exposing vulnerabilities",
            "<b>Denial of Service (DoS):</b> Attacks making services unavailable",
            "<b>Malicious Insiders:</b> Employees or contractors with malicious intent",
            "<b>Shared Technology:</b> Vulnerabilities in multi-tenant environment",
            "<b>Insufficient Due Diligence:</b> Not understanding provider's security measures"
        ]

        for issue in security_issues:
            self.story.append(Paragraph(f"• {issue}", self.styles['BulletText']))

        self.story.append(Spacer(1, 0.15*inch))

        # Security Solutions
        self.story.append(Paragraph("Security Solutions and Best Practices:",
                                   self.styles['SubHeading']))

        solutions = [
            "<b>Data Encryption:</b> Encrypt data at rest and in transit using strong algorithms",
            "<b>Identity & Access Management (IAM):</b> Strong authentication and authorization",
            "<b>Multi-Factor Authentication (MFA):</b> Additional layer of security for login",
            "<b>Regular Backups:</b> Automatic and frequent data backups",
            "<b>Firewalls:</b> Network security to monitor and control traffic",
            "<b>Security Audits:</b> Regular assessment of security measures",
            "<b>Data Loss Prevention (DLP):</b> Tools to prevent data leakage",
            "<b>Intrusion Detection Systems (IDS):</b> Monitor for suspicious activities",
            "<b>Security Training:</b> Educate users about security best practices",
            "<b>Compliance Monitoring:</b> Ensure adherence to regulations (GDPR, HIPAA)"
        ]

        for sol in solutions:
            self.story.append(Paragraph(f"• {sol}", self.styles['BulletText']))

        self.story.append(Spacer(1, 0.15*inch))

        # SLA
        self.story.append(Paragraph("C. Service Level Agreement (SLA):",
                                   self.styles['SubHeading']))
        self.story.append(Paragraph(
            "<u><b>Definition:</b></u> SLA is a contract between cloud service provider and customer "
            "that defines the level of service expected. It specifies metrics, responsibilities, "
            "and guarantees.",
            self.styles['CustomBody']))
        self.story.append(Spacer(1, 0.1*inch))

        self.story.append(Paragraph("<b>Key Components of SLA:</b>",
                                   self.styles['CustomBody']))

        sla_components = [
            "<b>Uptime Guarantee:</b> Percentage of time service will be available (e.g., 99.9%)",
            "<b>Performance Metrics:</b> Response time, latency, throughput",
            "<b>Security Measures:</b> Data protection and privacy guarantees",
            "<b>Support Response Time:</b> How quickly provider responds to issues",
            "<b>Disaster Recovery:</b> Backup and recovery procedures",
            "<b>Penalties:</b> Compensation if provider fails to meet SLA terms",
            "<b>Termination Clause:</b> Conditions for ending the agreement"
        ]

        for comp in sla_components:
            self.story.append(Paragraph(f"• {comp}", self.styles['BulletText']))

        self.story.append(Spacer(1, 0.1*inch))

        self.story.append(Paragraph("<b>Importance of SLA:</b>",
                                   self.styles['CustomBody']))

        sla_importance = [
            "Sets clear expectations between provider and customer",
            "Ensures accountability and transparency",
            "Provides legal protection for both parties",
            "Helps measure service quality",
            "Builds trust in cloud services"
        ]

        for imp in sla_importance:
            self.story.append(Paragraph(f"• {imp}", self.styles['BulletText']))

        self.story.append(PageBreak())

    def add_unit_5(self):
        """Add Unit 5: Cloud Applications and Trends"""
        self.story.append(Paragraph("UNIT 5 – CLOUD APPLICATIONS AND TRENDS",
                                   self.styles['UnitHeading']))
        self.story.append(Spacer(1, 0.2*inch))

        # Cloud Applications
        self.story.append(Paragraph("A. Cloud Applications and Use Cases:",
                                   self.styles['SubHeading']))
        self.story.append(Paragraph(
            "Cloud computing is used across various industries and sectors. Here are major applications:",
            self.styles['CustomBody']))
        self.story.append(Spacer(1, 0.1*inch))

        applications = [
            "<b>1. E-commerce:</b> Online stores like Amazon, Flipkart use cloud for scalability during high traffic",
            "<b>2. Healthcare:</b> Electronic health records (EHR), telemedicine, medical imaging storage",
            "<b>3. Education:</b> Online learning platforms (Coursera, Khan Academy), virtual classrooms",
            "<b>4. Banking & Finance:</b> Online banking, mobile payments, fraud detection",
            "<b>5. Entertainment:</b> Streaming services (Netflix, Spotify, YouTube)",
            "<b>6. Government:</b> E-governance, citizen services, data management",
            "<b>7. Business Applications:</b> CRM (Salesforce), ERP systems, HR management",
            "<b>8. Social Media:</b> Facebook, Twitter, Instagram run on cloud infrastructure",
            "<b>9. Gaming:</b> Cloud gaming services (Google Stadia, Xbox Cloud Gaming)",
            "<b>10. Big Data & Analytics:</b> Processing large datasets, business intelligence"
        ]

        for app in applications:
            self.story.append(Paragraph(app, self.styles['BulletText']))

        self.story.append(Spacer(1, 0.15*inch))

        # Cloud Migration
        self.story.append(Paragraph("B. Cloud Migration:", self.styles['SubHeading']))
        self.story.append(Paragraph(
            "<u><b>Definition:</b></u> Cloud migration is the process of moving data, applications, "
            "and IT infrastructure from on-premises or legacy systems to cloud environment.",
            self.styles['CustomBody']))
        self.story.append(Spacer(1, 0.1*inch))

        self.story.append(Paragraph("<b>Types of Cloud Migration:</b>",
                                   self.styles['SubHeading']))

        migration_types = [
            "<b>Rehosting (Lift and Shift):</b> Moving applications without changes",
            "<b>Replatforming:</b> Making minor optimizations before migration",
            "<b>Refactoring:</b> Redesigning application to take full advantage of cloud",
            "<b>Repurchasing:</b> Moving to different cloud-based product (SaaS)",
            "<b>Retiring:</b> Shutting down applications no longer needed",
            "<b>Retaining:</b> Keeping some applications on-premises"
        ]

        for mtype in migration_types:
            self.story.append(Paragraph(f"• {mtype}", self.styles['BulletText']))

        self.story.append(Spacer(1, 0.1*inch))

        self.story.append(Paragraph("<b>Steps in Cloud Migration:</b>",
                                   self.styles['CustomBody']))

        migration_steps = [
            "<b>Step 1:</b> Assess current infrastructure and applications",
            "<b>Step 2:</b> Choose right cloud provider and service model",
            "<b>Step 3:</b> Plan migration strategy",
            "<b>Step 4:</b> Prepare and backup data",
            "<b>Step 5:</b> Execute migration in phases",
            "<b>Step 6:</b> Test thoroughly after migration",
            "<b>Step 7:</b> Optimize and monitor performance"
        ]

        for step in migration_steps:
            self.story.append(Paragraph(step, self.styles['BulletText']))

        self.story.append(Spacer(1, 0.1*inch))

        self.story.append(Paragraph("<b>Benefits of Cloud Migration:</b>",
                                   self.styles['CustomBody']))

        migration_benefits = [
            "Reduced IT infrastructure costs",
            "Improved scalability and flexibility",
            "Better disaster recovery capabilities",
            "Enhanced collaboration",
            "Access to latest technologies",
            "Focus on core business instead of IT management"
        ]

        for ben in migration_benefits:
            self.story.append(Paragraph(f"• {ben}", self.styles['BulletText']))

        self.story.append(Spacer(1, 0.15*inch))

        # Latest Trends
        self.story.append(Paragraph("C. Latest Trends in Cloud Computing:",
                                   self.styles['SubHeading']))

        trends = [
            "<b>1. Multi-Cloud Strategy:</b> Using services from multiple cloud providers to avoid vendor lock-in and optimize costs",

            "<b>2. Edge Computing:</b> Processing data closer to source (IoT devices) rather than centralized cloud for faster response",

            "<b>3. Serverless Computing:</b> Running applications without managing servers. Pay only for actual compute time (AWS Lambda, Azure Functions)",

            "<b>4. AI and Machine Learning in Cloud:</b> Cloud providers offering AI/ML services for easy integration (Google AI, Azure AI, AWS SageMaker)",

            "<b>5. Kubernetes and Container Orchestration:</b> Managing containerized applications at scale",

            "<b>6. Cloud-Native Development:</b> Building applications specifically designed for cloud environment using microservices",

            "<b>7. Quantum Computing as a Service:</b> Cloud providers offering access to quantum computers",

            "<b>8. Green Cloud Computing:</b> Focus on energy-efficient and environmentally friendly data centers",

            "<b>9. Zero Trust Security:</b> Never trust, always verify approach to cloud security",

            "<b>10. Cloud Gaming:</b> Playing high-end games without expensive hardware"
        ]

        for trend in trends:
            self.story.append(Paragraph(trend, self.styles['BulletText']))
            self.story.append(Spacer(1, 0.05*inch))

        self.story.append(Spacer(1, 0.15*inch))

        # Future of Cloud
        self.story.append(Paragraph("D. Future of Cloud Computing:",
                                   self.styles['SubHeading']))

        future = [
            "Increased adoption across all industries",
            "More intelligent and automated cloud services",
            "Better integration with emerging technologies (IoT, 5G, AI)",
            "Enhanced security measures and privacy protection",
            "Sustainability and green computing focus",
            "Democratization of technology access",
            "Hybrid and multi-cloud becoming standard"
        ]

        for fut in future:
            self.story.append(Paragraph(f"• {fut}", self.styles['BulletText']))

        self.story.append(Spacer(1, 0.2*inch))

        # Conclusion
        self.story.append(Paragraph("Conclusion:", self.styles['SubHeading']))
        self.story.append(Paragraph(
            "Cloud computing has revolutionized the way we use technology. From small startups "
            "to large enterprises, everyone is moving to cloud for its benefits. Understanding "
            "cloud concepts, models, security, and latest trends is essential for IT professionals. "
            "As technology evolves, cloud computing will continue to play crucial role in digital transformation.",
            self.styles['CustomBody']))

    def generate_pdf(self):
        """Generate the complete PDF document"""
        # Add all sections
        self.add_title_page()
        self.add_unit_1()
        self.add_unit_2()
        self.add_unit_3()
        self.add_unit_4()
        self.add_unit_5()

        # Build PDF
        self.doc.build(self.story)
        print(f"PDF generated successfully: {self.filename}")

# Main execution
if __name__ == "__main__":
    generator = CloudNotesGenerator("Cloud_Computing_Full_Notes_MSBTE.pdf")
    generator.generate_pdf()

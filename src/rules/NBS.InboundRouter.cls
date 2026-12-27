/// 
Class NBS.InboundRouter Extends Ens.Rule.Definition
{

Parameter RuleAssistClass = "EnsLib.HL7.MsgRouter.RuleAssist";

XData RuleDefinition [ XMLNamespace = "http://www.intersystems.com/rule" ]
{
<ruleDefinition alias="" context="EnsLib.HL7.MsgRouter.RoutingEngine" production="NBSDEVPKG.FoundationProduction">
<ruleSet name="" effectiveBegin="" effectiveEnd="">
<rule name="">
<when condition="Document.Name=&quot;ADT_A04&quot;" comment="">
<send transform="NBS.NormalizeADT" target="PatientWorkflow"></send>
</when>
<when condition="Document.Name=&quot;ADT_A08&quot;" comment="">
<send transform="" target="PatientUpdateOutput"></send>
</when>
</rule>
</ruleSet>
</ruleDefinition>
}

}

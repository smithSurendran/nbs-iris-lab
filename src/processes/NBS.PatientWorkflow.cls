/// 
Class NBS.PatientWorkflow Extends Ens.BusinessProcessBPL
{

/// BPL Definition
XData BPL [ XMLNamespace = "http://www.intersystems.com/bpl" ]
{
<process language='objectscript' request='Ens.Request' response='Ens.Response' height='2000' width='2000' >
<sequence xend='905' yend='784' >
<if name='HasPatientID' condition='request.GetValueAt("PID:3(1).1")&apos;=""' xpos='926' ypos='232' xend='906' yend='619' >
<true>
<call name='ExportPatient' target='PatientOutput' async='1' xpos='727' ypos='406' >
<request type='EnsLib.HL7.Message' >
<assign property="callrequest" value="request" action="set" />
</request>
<response type='Ens.Response' />
</call>
</true>
<false>
<call name='SendToReview' target='ReviewOutput' async='1' xpos='1141' ypos='402' >
<request type='EnsLib.HL7.Message' >
<assign property="callrequest" value="request" action="set" />
</request>
<response type='Ens.Response' />
</call>
</false>
</if>
</sequence>
</process>
}

Storage Default
{
<Type>%Storage.Persistent</Type>
}

}

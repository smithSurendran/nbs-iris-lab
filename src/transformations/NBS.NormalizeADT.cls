Class NBS.NormalizeADT Extends Ens.DataTransformDTL [ DependsOn = EnsLib.HL7.Message ]
{

Parameter GENERATEEMPTYSEGMENTS = 0;

Parameter IGNOREMISSINGSOURCE = 1;

Parameter REPORTERRORS = 1;

Parameter TREATEMPTYREPEATINGFIELDASNULL = 0;

XData DTL [ XMLNamespace = "http://www.intersystems.com/dtl" ]
{
<transform sourceClass='EnsLib.HL7.Message' targetClass='EnsLib.HL7.Message' sourceDocType='2.5.1:ADT_A01' targetDocType='2.5.1:ADT_A01' create='copy' language='objectscript' >
<assign value='"NBSREGISTRY"' property='target.{MSH:ReceivingApplication.NamespaceID}' action='set' />
<assign value='"DEMOLAB"' property='target.{MSH:ReceivingFacility.NamespaceID}' action='set' />
</transform>
}

}

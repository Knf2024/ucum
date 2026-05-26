<?xml version="1.0" encoding="UTF-8"?>
<xsl:transform version="2.0"
	       xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
	       xmlns:f="f"
	       exclude-result-prefixes="f xsl">

   <xsl:import href="ucum-format-function.xsl"/>
   <xsl:output method="xml" indent="yes" encoding="UTF-8"/>
   <xsl:strip-space elements="*"/>

   <xsl:template match="/|@*|node()">
      <xsl:apply-templates select="@*|node()"/>
   </xsl:template>

   <xsl:template match="/*">
      <test-results>
         <meta>
            <prefix-regex><xsl:value-of select="$prefix-regex"/></prefix-regex>
            <metric-regex><xsl:value-of select="$metric-regex"/></metric-regex>
            <non-metric-regex><xsl:value-of select="$non-metric-regex"/></non-metric-regex>
         </meta>
         <xsl:apply-templates select="@*|node()"/>
      </test-results>
   </xsl:template>

   <xsl:template match="/*/*">
      <xsl:apply-templates select="@*|node()"/>
   </xsl:template>

   <xsl:template match="@unit">
      <result unit="{.}">
         <formatted><xsl:sequence select="f:formatUnit(.)"/></formatted>
      </result>
   </xsl:template>

</xsl:transform>


XML_SCHEMA = """<?xml version="1.0" encoding="UTF-8"?>
<!--
Version: V4 
Created: 02-Dec-2026
-->
<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema" elementFormDefault="qualified" attributeFormDefault="unqualified">
	<xs:element name="invoice">
		<xs:complexType>
			<xs:sequence>
				<xs:element name="header">
					<xs:complexType>
						<xs:sequence>
							<xs:element name="invoice_number">
								<xs:simpleType>
									<xs:restriction base="xs:string">
										<xs:minLength value="10"/>
										<xs:maxLength value="10"/>
										<xs:pattern value="[I]{1}[N]{1}[V]{1}[-]{1}[0-9]{6}"/>
									</xs:restriction>
								</xs:simpleType>
							</xs:element>
							<xs:element name="timestamp">
								<xs:simpleType>
									<xs:restriction base="xs:dateTime">
										<xs:minInclusive value="2026-01-12T09:00:00Z"/>
									</xs:restriction>
								</xs:simpleType>
							</xs:element>
							<xs:element name="customer">
								<xs:simpleType>
									<xs:restriction base="xs:string">
										<xs:minLength value="1"/>
										<xs:maxLength value="30"/>
										<xs:pattern value=".*\S.*"/>
										<!-- to avoid empty space input "  " -->
									</xs:restriction>
								</xs:simpleType>
							</xs:element>
							<xs:element name="vat_number">
								<xs:simpleType>
									<xs:restriction base="xs:string">
										<xs:minLength value="10"/>
										<xs:maxLength value="12"/>
										<xs:pattern value="ATU[0-9]{8}"/>
										<xs:pattern value="CZ[0-9]{8,10}"/>
										<xs:pattern value="DE[0-9]{9}"/>
										<xs:pattern value="PL[0-9]{10}"/>
										<xs:pattern value="SK[0-9]{10}"/>
										<!-- to avoid empty space input "  " -->
									</xs:restriction>
								</xs:simpleType>
							</xs:element>
							<xs:element name="payment_status">
								<xs:simpleType>
									<xs:restriction base="xs:string">
										<xs:pattern value="Paid|Pending"/>
									</xs:restriction>
								</xs:simpleType>
							</xs:element>
							<xs:element name="to_be_paid_till" minOccurs="0" maxOccurs="1">
								<xs:simpleType>
									<xs:restriction base="xs:dateTime">
										<xs:minInclusive value="2026-01-12T09:00:00Z"/>
									</xs:restriction>
								</xs:simpleType>
							</xs:element>
							<xs:element name="currency">
								<xs:simpleType>
									<xs:restriction base="xs:string">
										<xs:enumeration value="EUR"/>
										<xs:enumeration value="USD"/>
										<xs:enumeration value="CZK"/>
									</xs:restriction>
								</xs:simpleType>
							</xs:element>
							<xs:element name="total_price">
								<xs:complexType>
									<xs:sequence>
										<xs:element name="products">
											<xs:complexType>
												<xs:sequence>
													<xs:element name="vat_included">
														<xs:simpleType>
															<xs:restriction base="xs:decimal">
																<xs:fractionDigits value="2"/>
																<xs:maxInclusive value="10000000"/>
																<xs:minInclusive value="0.01"/>
															</xs:restriction>
														</xs:simpleType>
													</xs:element>
													<xs:element name="vat_excluded">
														<xs:simpleType>
															<xs:restriction base="xs:decimal">
																<xs:fractionDigits value="2"/>
																<xs:maxInclusive value="10000000"/>
																<xs:minInclusive value="0.01"/>
															</xs:restriction>
														</xs:simpleType>
													</xs:element>
												</xs:sequence>
											</xs:complexType>
										</xs:element>
										<xs:element name="services">
											<xs:complexType>
												<xs:sequence>
													<xs:element name="vat_included">
														<xs:simpleType>
															<xs:restriction base="xs:decimal">
																<xs:fractionDigits value="2"/>
																<xs:maxInclusive value="10000000"/>
																<xs:minInclusive value="0.00"/>
															</xs:restriction>
														</xs:simpleType>
													</xs:element>
													<xs:element name="vat_excluded">
														<xs:simpleType>
															<xs:restriction base="xs:decimal">
																<xs:fractionDigits value="2"/>
																<xs:maxInclusive value="10000000"/>
																<xs:minInclusive value="0.00"/>
															</xs:restriction>
														</xs:simpleType>
													</xs:element>
												</xs:sequence>
											</xs:complexType>
										</xs:element>
									</xs:sequence>
								</xs:complexType>
							</xs:element>
							<xs:element name="transport">
								<xs:complexType>
									<xs:sequence>
										<xs:element name="company">
											<xs:simpleType>
												<xs:restriction base="xs:string">
													<xs:enumeration value="dhl"/>
													<xs:enumeration value="fedex"/>
													<xs:enumeration value="gls"/>
													<xs:enumeration value="packeta"/>
													<xs:enumeration value="ups"/>
												</xs:restriction>
											</xs:simpleType>
										</xs:element>
										<xs:element name="country_code">
											<xs:simpleType>
												<xs:restriction base="xs:string">
													<xs:enumeration value="AT"/>
													<xs:enumeration value="CZ"/>
													<xs:enumeration value="DE"/>
													<xs:enumeration value="PL"/>
													<xs:enumeration value="SK"/>
												</xs:restriction>
											</xs:simpleType>
										</xs:element>
									</xs:sequence>
								</xs:complexType>
							</xs:element>
						</xs:sequence>
					</xs:complexType>
				</xs:element>
				<xs:element name="detail" maxOccurs="30">
					<xs:complexType>
						<xs:sequence>
							<xs:element name="category">
								<xs:simpleType>
									<xs:restriction base="xs:string">
										<xs:enumeration value="Gaming"/>
										<xs:enumeration value="Households"/>
										<xs:enumeration value="MajorAppliances"/>
										<xs:enumeration value="MobilePhones"/>
										<xs:enumeration value="PCsAndLaptops"/>
										<xs:enumeration value="Tablets"/>
										<xs:enumeration value="TV"/>
									</xs:restriction>
								</xs:simpleType>
							</xs:element>
							<xs:element name="product">
								<xs:complexType>
									<xs:sequence>
										<xs:element name="brand">
											<xs:simpleType>
												<xs:restriction base="xs:string">
													<xs:minLength value="1"/>
													<xs:maxLength value="30"/>
													<xs:pattern value=".*\S.*"/>
													<!-- to avoid empty space input "  " -->
												</xs:restriction>
											</xs:simpleType>
										</xs:element>
										<xs:element name="name">
											<xs:simpleType>
												<xs:restriction base="xs:string">
													<xs:minLength value="1"/>
													<xs:maxLength value="30"/>
													<xs:pattern value=".*\S.*"/>
													<!-- to avoid empty space input "  " -->
												</xs:restriction>
											</xs:simpleType>
										</xs:element>
										<xs:element name="specification" minOccurs="0" maxOccurs="1">
											<xs:simpleType>
												<xs:restriction base="xs:string">
													<xs:minLength value="1"/>
													<xs:maxLength value="50"/>
													<xs:pattern value=".*\S.*"/>
													<!-- to avoid empty space input "  " -->
												</xs:restriction>
											</xs:simpleType>
										</xs:element>
										<xs:element name="price">
											<xs:complexType>
												<xs:sequence>
													<xs:element name="vat_included">
														<xs:simpleType>
															<xs:restriction base="xs:decimal">
																<xs:minInclusive value="0.00"/>
																<xs:maxInclusive value="150000"/>
																<xs:fractionDigits value="2"/>
															</xs:restriction>
														</xs:simpleType>
													</xs:element>
													<xs:element name="vat_excluded">
														<xs:simpleType>
															<xs:restriction base="xs:decimal">
																<xs:minInclusive value="0.00"/>
																<xs:maxInclusive value="150000"/>
																<xs:fractionDigits value="2"/>
															</xs:restriction>
														</xs:simpleType>
													</xs:element>
												</xs:sequence>
											</xs:complexType>
										</xs:element>
									</xs:sequence>
								</xs:complexType>
							</xs:element>
							<xs:element name="additional_service">
								<xs:complexType>
									<xs:sequence>
										<xs:element name="type">
											<xs:simpleType>
												<xs:restriction base="xs:string">
													<xs:enumeration value="None"/>
													<xs:enumeration value="ExtendedWarranty"/>
													<xs:enumeration value="Insurance"/>
												</xs:restriction>
											</xs:simpleType>
										</xs:element>
										<xs:element name="price">
											<xs:complexType>
												<xs:sequence>
													<xs:element name="vat_included">
														<xs:simpleType>
															<xs:restriction base="xs:decimal">
																<xs:minInclusive value="0.00"/>
																<xs:maxInclusive value="150000"/>
																<xs:fractionDigits value="2"/>
															</xs:restriction>
														</xs:simpleType>
													</xs:element>
													<xs:element name="vat_excluded">
														<xs:simpleType>
															<xs:restriction base="xs:decimal">
																<xs:minInclusive value="0.00"/>
																<xs:maxInclusive value="150000"/>
																<xs:fractionDigits value="2"/>
															</xs:restriction>
														</xs:simpleType>
													</xs:element>
												</xs:sequence>
											</xs:complexType>
										</xs:element>
									</xs:sequence>
								</xs:complexType>
							</xs:element>
							<xs:element name="customer_review">
								<xs:complexType>
									<xs:attribute name="score" use="required">
										<xs:simpleType>
											<xs:restriction base="xs:decimal">
												<xs:fractionDigits value="1"/>
												<xs:minInclusive value="0"/>
												<xs:maxInclusive value="5"/>
											</xs:restriction>
										</xs:simpleType>
									</xs:attribute>
									<xs:attribute name="count" use="required">
										<xs:simpleType>
											<xs:restriction base="xs:nonNegativeInteger">
												<xs:minInclusive value="0"/>
												<xs:maxInclusive value="1000000"/>
											</xs:restriction>
										</xs:simpleType>
									</xs:attribute>
								</xs:complexType>
							</xs:element>
						</xs:sequence>
						<xs:attribute name="id" use="required">
							<xs:simpleType>
								<xs:restriction base="xs:positiveInteger">
									<xs:minInclusive value="1"/>
									<xs:maxInclusive value="30"/>
								</xs:restriction>
							</xs:simpleType>
						</xs:attribute>
						<xs:attribute name="item_condition" use="required">
							<xs:simpleType>
								<xs:restriction base="xs:string">
									<xs:enumeration value="New"/>
									<xs:enumeration value="OpenBox"/>
									<xs:enumeration value="Used"/>
								</xs:restriction>
							</xs:simpleType>
						</xs:attribute>
					</xs:complexType>
				</xs:element>
			</xs:sequence>
		</xs:complexType>
		<xs:unique name="unique_detail_id">
			<xs:selector xpath="detail"/>
			<xs:field xpath="@id"/>
		</xs:unique>
	</xs:element>
</xs:schema>
"""



# F1 structures 
XML_SCENARIO_1 = """<?xml version="1.0" encoding="UTF-8"?>
<invoice>
	<header>
		<invoice_number>INV-111112</invoice_number>
		<timestamp>2026-12-02T09:00:00Z</timestamp>
		<customer>ABC s.r.o.</customer>
		<vat_number>DE354289372</vat_number>
		<payment_status>Paid</payment_status>
		<currency>EUR</currency>
		<total_price>
			<products>
				<vat_included>13195.60</vat_included>
				<vat_excluded>11119.95</vat_excluded>
			</products>
			<services>
				<vat_included>438.58</vat_included>
				<vat_excluded>368.57</vat_excluded>
			</services>
		</total_price>
		<transport>
			<company>packeta</company>
			<country_code>DE</country_code>
		</transport>
	</header>
	<detail id="1" item_condition="New">
		<category>PCsAndLaptops</category>
		<product>
			<brand>HP</brand>
			<name>ProBook 4 G1</name>
			<price>
				<vat_included>1360.85</vat_included>
				<vat_excluded>1143.57</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>105.21</vat_included>
				<vat_excluded>88.41</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="0" count="0"/>
	</detail>
	<detail id="2" item_condition="OpenBox">
		<category>MajorAppliances</category>
		<product>
			<brand>Siguro</brand>
			<name>SmartCare Slim F710W</name>
			<price>
				<vat_included>307.89</vat_included>
				<vat_excluded>254.45</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>50.00</vat_included>
				<vat_excluded>42.02</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.7" count="22"/>
	</detail>
	<detail id="3" item_condition="OpenBox">
		<category>TV</category>
		<product>
			<brand>Samsung</brand>
			<name>The Frame QE32LS03C</name>
			<specification>32"</specification>
			<price>
				<vat_included>323.90</vat_included>
				<vat_excluded>272.18</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.5" count="36"/>
	</detail>
	<detail id="4" item_condition="Used">
		<category>Gaming</category>
		<product>
			<brand>Millennium</brand>
			<name>Arcade Neo</name>
			<specification>retro console</specification>
			<price>
				<vat_included>45.90</vat_included>
				<vat_excluded>38.57</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>5.00</vat_included>
				<vat_excluded>4.20</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4" count="1"/>
	</detail>
	<detail id="5" item_condition="New">
		<category>PCsAndLaptops</category>
		<product>
			<brand>HP</brand>
			<name>ProBook X360 435 G10</name>
			<specification>13.3FHD TS R7-7730U 2X16GB 1TB W11P 3/3/3</specification>
			<price>
				<vat_included>1638.00</vat_included>
				<vat_excluded>1376.47</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4" count="12"/>
	</detail>
	<detail id="6" item_condition="New">
		<category>MobilePhones</category>
		<product>
			<brand>Samsung</brand>
			<name>Galaxy S26 12GB/256GB</name>
			<specification>Cobalt Violet</specification>
			<price>
				<vat_included>684.98</vat_included>
				<vat_excluded>575.61</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>47.95</vat_included>
				<vat_excluded>40.29</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.8" count="128"/>
	</detail>
	<detail id="7" item_condition="New">
		<category>Tablets</category>
		<product>
			<brand>Apple</brand>
			<name>iPad 11" 128GB</name>
			<specification>WiFi Silver 2025</specification>
			<price>
				<vat_included>459.90</vat_included>
				<vat_excluded>386.47</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>30.65</vat_included>
				<vat_excluded>25.76</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.8" count="257"/>
	</detail>
	<detail id="8" item_condition="New">
		<category>Tablets</category>
		<product>
			<brand>Apple</brand>
			<name>iPad 11" 128GB</name>
			<specification>WiFi Silver 2025</specification>
			<price>
				<vat_included>459.90</vat_included>
				<vat_excluded>386.47</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>00.00</vat_included>
				<vat_excluded>00.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.8" count="257"/>
	</detail>
	<detail id="9" item_condition="OpenBox">
		<category>Tablets</category>
		<product>
			<brand>Oukitel</brand>
			<name>RT8 6GB/256GB</name>
			<specification>Orange</specification>
			<price>
				<vat_included>378.90</vat_included>
				<vat_excluded>353.91</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>00.00</vat_included>
				<vat_excluded>00.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="3.5" count="4"/>
	</detail>
	<detail id="10" item_condition="Used">
		<category>TV</category>
		<product>
			<brand>LG</brand>
			<name>27LX6TDGA StanbyME 2</name>
			<specification>27"</specification>
			<price>
				<vat_included>819.90</vat_included>
				<vat_excluded>688.99</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>21.45</vat_included>
				<vat_excluded>18.03</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="5" count="5"/>
	</detail>
	<detail id="11" item_condition="New">
		<category>MajorAppliances</category>
		<product>
			<brand>Xiaomi</brand>
			<name>Smart Air Purifier 4 Pro</name>
			<price>
				<vat_included>211.90</vat_included>
				<vat_excluded>178.07</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>11.99</vat_included>
				<vat_excluded>10.08</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.9" count="29"/>
	</detail>
	<detail id="12" item_condition="New">
		<category>Gaming</category>
		<product>
			<brand>HyperX</brand>
			<name>Cloud Earbuds III S</name>
			<specification>Red</specification>
			<price>
				<vat_included>59.90</vat_included>
				<vat_excluded> 50.34</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>3.12</vat_included>
				<vat_excluded>2.62</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="0" count="0"/>
	</detail>
	<detail id="13" item_condition="New">
		<category>Gaming</category>
		<product>
			<brand>HyperX</brand>
			<name>Cloud Flight 2</name>
			<specification>Wireless Lavender Gaming Headset</specification>
			<price>
				<vat_included>128.90</vat_included>
				<vat_excluded>108.32</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>13.12</vat_included>
				<vat_excluded>11.03</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="0" count="0"/>
	</detail>
	<detail id="14" item_condition="OpenBox">
		<category>PCsAndLaptops</category>
		<product>
			<brand>HP</brand>
			<name>DeskJet 2910</name>
			<price>
				<vat_included>36.90</vat_included>
				<vat_excluded>31.01</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>00.00</vat_included>
				<vat_excluded>00.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="3.7" count="17"/>
	</detail>
	<detail id="15" item_condition="New">
		<category>PCsAndLaptops</category>
		<product>
			<brand>Apple</brand>
			<name>MacBook Pro 16"</name>
			<specification>with PROLED XDR display M5 PRO GER 2026 silver</specification>
			<price>
				<vat_included>4559.00</vat_included>
				<vat_excluded>3831.09</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>137.19</vat_included>
				<vat_excluded>115.29</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="0" count="0"/>
	</detail>
	<detail id="16" item_condition="New">
		<category>MobilePhones</category>
		<product>
			<brand>Motorola</brand>
			<name>EDGE 70 Fusion Power 8GB/256GB</name>
			<specification>Pantone Orient Blue</specification>
			<price>
				<vat_included>309.90</vat_included>
				<vat_excluded>260.42</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>12.90</vat_included>
				<vat_excluded>10.84</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4" count="4"/>
	</detail>
	<detail id="17" item_condition="New">
		<category>MobilePhones</category>
		<product>
			<brand>Google</brand>
			<name>Pixel 11 256GB</name>
			<specification>Frost</specification>
			<price>
				<vat_included>699</vat_included>
				<vat_excluded>587.39</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.2" count="11"/>
	</detail>
	<detail id="18" item_condition="Used">
		<category>MobilePhones</category>
		<product>
			<brand>Samsung</brand>
			<name>Galaxy S26 12GB/256GB</name>
			<specification>Cobalt Violet</specification>
			<price>
				<vat_included>709.98</vat_included>
				<vat_excluded>596.62</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.8" count="129"/>
	</detail>
</invoice>
"""

XML_SCENARIO_2 = """<?xml version="1.0" encoding="UTF-8"?>
<invoice>
	<header>
		<invoice_number>INV-125113</invoice_number>
		<timestamp>2026-12-02T09:00:00Z</timestamp>
		<customer>ABC s.r.o.</customer>
		<vat_number>ATU36278199</vat_number>
		<payment_status>Paid</payment_status>
		<to_be_paid_till>2026-12-01T12:24:11Z</to_be_paid_till>
		<currency>EUR</currency>
		<total_price>
			<products>
				<vat_included>13255.50</vat_included>
				<vat_excluded>11170.29</vat_excluded>
			</products>
			<services>
				<vat_included>441.70</vat_included>
				<vat_excluded>371.19</vat_excluded>
			</services>
		</total_price>
		<transport>
			<company>dhl</company>
			<country_code>DE</country_code>
		</transport>
	</header>
	<detail id="1" item_condition="New">
		<category>PCsAndLaptops</category>
		<product>
			<brand>HP</brand>
			<name>ProBook 4 G1</name>
			<price>
				<vat_included>1360.85</vat_included>
				<vat_excluded>1143.57</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>105.21</vat_included>
				<vat_excluded>88.41</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="0" count="0"/>
	</detail>
	<detail id="2" item_condition="OpenBox">
		<category>MajorAppliances</category>
		<product>
			<brand>Siguro</brand>
			<name>SmartCare Slim F710W</name>
			<price>
				<vat_included>307.89</vat_included>
				<vat_excluded>254.45</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>50.00</vat_included>
				<vat_excluded>42.02</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.7" count="22"/>
	</detail>
	<detail id="3" item_condition="OpenBox">
		<category>TV</category>
		<product>
			<brand>Samsung</brand>
			<name>The Frame QE32LS03C</name>
			<specification>32"</specification>
			<price>
				<vat_included>323.90</vat_included>
				<vat_excluded>272.18</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.5" count="36"/>
	</detail>
	<detail id="4" item_condition="Used">
		<category>Gaming</category>
		<product>
			<brand>Millennium</brand>
			<name>Arcade Neo</name>
			<specification>retro console</specification>
			<price>
				<vat_included>45.90</vat_included>
				<vat_excluded>38.57</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>5.00</vat_included>
				<vat_excluded>4.20</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4" count="1"/>
	</detail>
	<detail id="5" item_condition="New">
		<category>PCsAndLaptops</category>
		<product>
			<brand>HP</brand>
			<name>ProBook X360 435 G10</name>
			<specification>13.3FHD TS R7-7730U 2X16GB 1TB W11P 3/3/3</specification>
			<price>
				<vat_included>1638.00</vat_included>
				<vat_excluded>1376.47</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4" count="12"/>
	</detail>
	<detail id="6" item_condition="New">
		<category>MobilePhones</category>
		<product>
			<brand>Samsung</brand>
			<name>Galaxy S26 12GB/256GB</name>
			<specification>Cobalt Violet</specification>
			<price>
				<vat_included>684.98</vat_included>
				<vat_excluded>575.61</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>47.95</vat_included>
				<vat_excluded>40.29</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.8" count="128"/>
	</detail>
	<detail id="7" item_condition="New">
		<category>Tablets</category>
		<product>
			<brand>Apple</brand>
			<name>iPad 11" 128GB</name>
			<specification>WiFi Silver 2025</specification>
			<price>
				<vat_included>459.90</vat_included>
				<vat_excluded>386.47</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>30.65</vat_included>
				<vat_excluded>25.76</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.8" count="257"/>
	</detail>
	<detail id="8" item_condition="New">
		<category>Tablets</category>
		<product>
			<brand>Apple</brand>
			<name>iPad 11" 128GB</name>
			<specification>WiFi Silver 2025</specification>
			<price>
				<vat_included>459.90</vat_included>
				<vat_excluded>386.47</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>00.00</vat_included>
				<vat_excluded>00.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.8" count="257"/>
	</detail>
	<detail id="9" item_condition="OpenBox">
		<category>Tablets</category>
		<product>
			<brand>Oukitel</brand>
			<name>RT8 6GB/256GB</name>
			<specification>Orange</specification>
			<price>
				<vat_included>378.90</vat_included>
				<vat_excluded>353.91</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>00.00</vat_included>
				<vat_excluded>00.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="3.5" count="4"/>
	</detail>
	<detail id="10" item_condition="Used">
		<category>TV</category>
		<product>
			<brand>LG</brand>
			<name>27LX6TDGA StanbyME 2</name>
			<specification>27"</specification>
			<price>
				<vat_included>819.90</vat_included>
				<vat_excluded>688.99</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>21.45</vat_included>
				<vat_excluded>18.03</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="5" count="5"/>
	</detail>
	<detail id="11" item_condition="New">
		<category>MajorAppliances</category>
		<product>
			<brand>Xiaomi</brand>
			<name>Smart Air Purifier 4 Pro</name>
			<price>
				<vat_included>211.90</vat_included>
				<vat_excluded>178.07</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>11.99</vat_included>
				<vat_excluded>10.08</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.9" count="29"/>
	</detail>
	<detail id="12" item_condition="New">
		<category>Gaming</category>
		<product>
			<brand>HyperX</brand>
			<name>Cloud Earbuds III S</name>
			<specification>Red</specification>
			<price>
				<vat_included>59.90</vat_included>
				<vat_excluded> 50.34</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>3.12</vat_included>
				<vat_excluded>2.62</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="0" count="0"/>
	</detail>
	<detail id="13" item_condition="New">
		<category>Gaming</category>
		<product>
			<brand>HyperX</brand>
			<name>Cloud Flight 2</name>
			<specification>Wireless Lavender Gaming Headset</specification>
			<price>
				<vat_included>128.90</vat_included>
				<vat_excluded>108.32</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>13.12</vat_included>
				<vat_excluded>11.03</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="0" count="0"/>
	</detail>
	<detail id="14" item_condition="OpenBox">
		<category>PCsAndLaptops</category>
		<product>
			<brand>HP</brand>
			<name>DeskJet 2910</name>
			<price>
				<vat_included>36.90</vat_included>
				<vat_excluded>31.01</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>00.00</vat_included>
				<vat_excluded>00.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="3.7" count="17"/>
	</detail>
	<detail id="15" item_condition="New">
		<category>PCsAndLaptops</category>
		<product>
			<brand>Apple</brand>
			<name>MacBook Pro 16"</name>
			<specification>with PROLED XDR display M5 PRO GER 2026 silver</specification>
			<price>
				<vat_included>4559.00</vat_included>
				<vat_excluded>3831.09</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>137.19</vat_included>
				<vat_excluded>115.29</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="0" count="0"/>
	</detail>
	<detail id="16" item_condition="New">
		<category>MobilePhones</category>
		<product>
			<brand>Motorola</brand>
			<name>EDGE 70 Fusion Power 8GB/256GB</name>
			<specification>Pantone Orient Blue</specification>
			<price>
				<vat_included>309.90</vat_included>
				<vat_excluded>260.42</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>12.90</vat_included>
				<vat_excluded>10.84</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4" count="4"/>
	</detail>
	<detail id="17" item_condition="New">
		<category>MobilePhones</category>
		<product>
			<brand>Google</brand>
			<name>Pixel 11 256GB</name>
			<specification>Frost</specification>
			<price>
				<vat_included>699</vat_included>
				<vat_excluded>587.39</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.2" count="11"/>
	</detail>
	<detail id="18" item_condition="Used">
		<category>MobilePhones</category>
		<product>
			<brand>Samsung</brand>
			<name>Galaxy S26 12GB/256GB</name>
			<specification>Cobalt Violet</specification>
			<price>
				<vat_included>709.98</vat_included>
				<vat_excluded>596.62</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.8" count="129"/>
	</detail>
	<detail id="19" item_condition="New">
		<category>Gaming</category>
		<product>
			<brand>HyperX</brand>
			<name>Cloud Earbuds III S</name>
			<specification>Red</specification>
			<price>
				<vat_included>59.90</vat_included>
				<vat_excluded>50.34</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>3.12</vat_included>
				<vat_excluded>2.62</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="0" count="0"/>
	</detail>
</invoice>
"""

XML_SCENARIO_3 = """<?xml version="1.0" encoding="UTF-8"?>
<invoice>
	<header>
		<invoice_number>INV-124537</invoice_number>
		<timestamp>2026-12-08T09:00:00Z</timestamp>
		<customer>ABC s.r.o.</customer>
		<vat_number>ATU37829653</vat_number>
		<payment_status>Pending</payment_status>
		<to_be_paid_till>2026-12-30T09:00:00Z</to_be_paid_till>
		<currency>CZK</currency>
		<total_price>
			<products>
				<vat_included>351778.25</vat_included>
				<vat_excluded>290725.59</vat_excluded>
			</products>
			<services>
				<vat_included>13500.50</vat_included>
				<vat_excluded>11164.87</vat_excluded>
			</services>
		</total_price>
		<transport>
			<company>fedex</company>
			<country_code>CZ</country_code>
		</transport>
	</header>
	<detail id="1" item_condition="New">
		<category>PCsAndLaptops</category>
		<product>
			<brand>HP</brand>
			<name>ProBook 4 G1</name>
			<price>
				<vat_included>34021.25</vat_included>
				<vat_excluded>28116.74</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>2630.25</vat_included>
				<vat_excluded>2173.76</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="0" count="0"/>
	</detail>
	<detail id="2" item_condition="OpenBox">
		<category>MajorAppliances</category>
		<product>
			<brand>Siguro</brand>
			<name>SmartCare Slim F710W</name>
			<price>
				<vat_included>7697.25</vat_included>
				<vat_excluded>6361.36</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>1250.00</vat_included>
				<vat_excluded>1033.06</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.7" count="22"/>
	</detail>
	<detail id="3" item_condition="OpenBox">
		<category>TV</category>
		<product>
			<brand>Samsung</brand>
			<name>The Frame QE32LS03C</name>
			<specification>32"</specification>
			<price>
				<vat_included>8097.50</vat_included>
				<vat_excluded>6692.15</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.5" count="36"/>
	</detail>
	<detail id="4" item_condition="Used">
		<category>Gaming</category>
		<product>
			<brand>Millennium</brand>
			<name>Arcade Neo</name>
			<specification>retro console</specification>
			<price>
				<vat_included>1147.50</vat_included>
				<vat_excluded>948.35</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>125.00</vat_included>
				<vat_excluded>103.31</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4" count="1"/>
	</detail>
	<detail id="5" item_condition="New">
		<category>PCsAndLaptops</category>
		<product>
			<brand>HP</brand>
			<name>ProBook X360 435 G10</name>
			<specification>13.3FHD TS R7-7730U 2X16GB 1TB W11P 3/3/3</specification>
			<price>
				<vat_included>40950.00</vat_included>
				<vat_excluded>33842.98</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4" count="12"/>
	</detail>
	<detail id="6" item_condition="New">
		<category>MobilePhones</category>
		<product>
			<brand>Samsung</brand>
			<name>Galaxy S26 12GB/256GB</name>
			<specification>Cobalt Violet</specification>
			<price>
				<vat_included>17124.50</vat_included>
				<vat_excluded>14152.48</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>1198.75</vat_included>
				<vat_excluded>990.70</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.8" count="128"/>
	</detail>
	<detail id="7" item_condition="New">
		<category>Tablets</category>
		<product>
			<brand>Apple</brand>
			<name>iPad 11" 128GB</name>
			<specification>WiFi Silver 2025</specification>
			<price>
				<vat_included>11497.50</vat_included>
				<vat_excluded>9502.07</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>766.25</vat_included>
				<vat_excluded>633.26</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.8" count="257"/>
	</detail>
	<detail id="8" item_condition="New">
		<category>Tablets</category>
		<product>
			<brand>Apple</brand>
			<name>iPad 11" 128GB</name>
			<specification>WiFi Silver 2025</specification>
			<price>
				<vat_included>11497.50</vat_included>
				<vat_excluded>9502.07</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.8" count="257"/>
	</detail>
	<detail id="9" item_condition="OpenBox">
		<category>Tablets</category>
		<product>
			<brand>Oukitel</brand>
			<name>RT8 6GB/256GB</name>
			<specification>Orange</specification>
			<price>
				<vat_included>8847.75</vat_included>
				<vat_excluded>7312.19</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="3.5" count="4"/>
	</detail>
	<detail id="10" item_condition="Used">
		<category>TV</category>
		<product>
			<brand>LG</brand>
			<name>27LX6TDGA StanbyME 2</name>
			<specification>27"</specification>
			<price>
				<vat_included>20497.50</vat_included>
				<vat_excluded>16940.08</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>536.25</vat_included>
				<vat_excluded>443.18</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="5" count="5"/>
	</detail>
	<detail id="11" item_condition="New">
		<category>MajorAppliances</category>
		<product>
			<brand>Xiaomi</brand>
			<name>Smart Air Purifier 4 Pro</name>
			<price>
				<vat_included>5297.50</vat_included>
				<vat_excluded>4378.10</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>299.75</vat_included>
				<vat_excluded>247.73</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.9" count="29"/>
	</detail>
	<detail id="12" item_condition="New">
		<category>Gaming</category>
		<product>
			<brand>HyperX</brand>
			<name>Cloud Earbuds III S</name>
			<specification>Red</specification>
			<price>
				<vat_included>1497.50</vat_included>
				<vat_excluded>1237.60</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>78.00</vat_included>
				<vat_excluded>64.46</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="0" count="0"/>
	</detail>
	<detail id="13" item_condition="New">
		<category>Gaming</category>
		<product>
			<brand>HyperX</brand>
			<name>Cloud Flight 2</name>
			<specification>Wireless Lavender Gaming Headset</specification>
			<price>
				<vat_included>3222.50</vat_included>
				<vat_excluded>2663.22</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>328.00</vat_included>
				<vat_excluded>271.07</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="0" count="0"/>
	</detail>
	<detail id="14" item_condition="OpenBox">
		<category>PCsAndLaptops</category>
		<product>
			<brand>HP</brand>
			<name>DeskJet 2910</name>
			<price>
				<vat_included>922.50</vat_included>
				<vat_excluded>762.40</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="3.7" count="17"/>
	</detail>
	<detail id="15" item_condition="New">
		<category>PCsAndLaptops</category>
		<product>
			<brand>Apple</brand>
			<name>MacBook Pro 14"</name>
			<specification>M5 PRO CZ 2026 Silver</specification>
			<price>
				<vat_included>65690.00</vat_included>
				<vat_excluded>54289.00</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>3429.75</vat_included>
				<vat_excluded>2834.50</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="0" count="0"/>
	</detail>
	<detail id="16" item_condition="New">
		<category>MobilePhones</category>
		<product>
			<brand>Motorola</brand>
			<name>EDGE 70 Fusion Power 8GB/256GB</name>
			<specification>Pantone Orient Blue</specification>
			<price>
				<vat_included>7747.50</vat_included>
				<vat_excluded>6402.89</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>322.50</vat_included>
				<vat_excluded>266.53</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4" count="4"/>
	</detail>
	<detail id="17" item_condition="New">
		<category>MobilePhones</category>
		<product>
			<brand>Google</brand>
			<name>Pixel 11 256GB</name>
			<specification>Frost</specification>
			<price>
				<vat_included>17475.00</vat_included>
				<vat_excluded>14442.15</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.2" count="11"/>
	</detail>
	<detail id="18" item_condition="Used">
		<category>MobilePhones</category>
		<product>
			<brand>Samsung</brand>
			<name>Galaxy S26 12GB/256GB</name>
			<specification>Cobalt Violet</specification>
			<price>
				<vat_included>17749.50</vat_included>
				<vat_excluded>14669.01</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.8" count="129"/>
	</detail>
	<detail id="19" item_condition="New">
		<category>PCsAndLaptops</category>
		<product>
			<brand>Acer</brand>
			<name>Aspire Lite 15 AL15-47P-R1RG</name>
			<specification>Ryzen 3 5400U, 15.6 FHD, 8GB RAM, 512GB SSD</specification>
			<price>
				<vat_included>8990.00</vat_included>
				<vat_excluded>7429.75</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.4" count="18"/>
	</detail>
	<detail id="20" item_condition="New">
		<category>Tablets</category>
		<product>
			<brand>Samsung</brand>
			<name>Galaxy Tab A11 64GB 4GB</name>
			<specification>64GB storage, 4GB RAM</specification>
			<price>
				<vat_included>3990.00</vat_included>
				<vat_excluded>3297.52</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>299.00</vat_included>
				<vat_excluded>247.11</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.7" count="6900"/>
	</detail>
	<detail id="21" item_condition="New">
		<category>TV</category>
		<product>
			<brand>LG</brand>
			<name>QNED Smart TV</name>
			<specification>LG QNED Smart television</specification>
			<price>
				<vat_included>10392.00</vat_included>
				<vat_excluded>8588.43</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="3.7" count="24"/>
	</detail>
	<detail id="22" item_condition="New">
		<category>Gaming</category>
		<product>
			<brand>Yenkee</brand>
			<name>YHP 30 ODYSSEY</name>
			<specification>Wireless gaming headset</specification>
			<price>
				<vat_included>1307.00</vat_included>
				<vat_excluded>1080.17</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>99.00</vat_included>
				<vat_excluded>81.82</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="5.0" count="1"/>
	</detail>
	<detail id="23" item_condition="New">
		<category>MobilePhones</category>
		<product>
			<brand>Motorola</brand>
			<name>Moto G87 5G</name>
			<specification>256GB, Pantone colour variant</specification>
			<price>
				<vat_included>7590.00</vat_included>
				<vat_excluded>6272.73</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>249.00</vat_included>
				<vat_excluded>205.79</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.5" count="138"/>
	</detail>
	<detail id="24" item_condition="New">
		<category>PCsAndLaptops</category>
		<product>
			<brand>ASUS</brand>
			<name>Zenbook 14 UX3405CA-OLED1526W</name>
			<specification>14-inch OLED notebook</specification>
			<price>
				<vat_included>28790.00</vat_included>
				<vat_excluded>23793.39</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>1499.00</vat_included>
				<vat_excluded>1238.84</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.9" count="16"/>
	</detail>
	<detail id="25" item_condition="New">
		<category>TV</category>
		<product>
			<brand>Samsung</brand>
			<name>43" Mini LED M1EH 4K</name>
			<specification>4K Smart TV, 2026 model</specification>
			<price>
				<vat_included>9739.00</vat_included>
				<vat_excluded>8048.76</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>399.00</vat_included>
				<vat_excluded>329.75</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.7" count="7800"/>
	</detail>
</invoice>
"""

XML_SCENARIO_4 = """<?xml version='1.0' encoding='utf-8'?>
<invoice>
	<header>
		<invoice_number>INV-168810</invoice_number>
		<timestamp>2026-12-02T09:00:00Z</timestamp>
		<customer>ABC s.r.o.</customer>
		<vat_number>ATU97635206</vat_number>
		<payment_status>Paid</payment_status>
		<currency>USD</currency>
		<total_price>
			<products>
				<vat_included>9039.46</vat_included>
				<vat_excluded>7630.06</vat_excluded>
			</products>
			<services>
				<vat_included>313.19</vat_included>
				<vat_excluded>263.19</vat_excluded>
			</services>
		</total_price>
		<transport>
			<company>ups</company>
			<country_code>AT</country_code>
		</transport>
	</header>
	<detail id="1" item_condition="New">
		<category>PCsAndLaptops</category>
		<product>
			<brand>HP</brand>
			<name>ProBook 4 G1</name>
			<price>
				<vat_included>1477.34</vat_included>
				<vat_excluded>1241.46</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>114.22</vat_included>
				<vat_excluded>95.98</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="0" count="0"/>
	</detail>
	<detail id="2" item_condition="OpenBox">
		<category>MajorAppliances</category>
		<product>
			<brand>Siguro</brand>
			<name>SmartCare Slim F710W</name>
			<price>
				<vat_included>334.25</vat_included>
				<vat_excluded>276.23</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>54.28</vat_included>
				<vat_excluded>45.62</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.7" count="0"/>
	</detail>
	<detail id="3" item_condition="OpenBox">
		<category>TV</category>
		<product>
			<brand>Samsung</brand>
			<name>The Frame QE32LS03C</name>
			<specification>32"</specification>
			<price>
				<vat_included>351.63</vat_included>
				<vat_excluded>295.48</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="0" count="0"/>
	</detail>
	<detail id="4" item_condition="Used">
		<category>Gaming</category>
		<product>
			<brand>Millennium</brand>
			<name>Arcade Neo</name>
			<specification>retro console</specification>
			<price>
				<vat_included>49.83</vat_included>
				<vat_excluded>41.87</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>5.43</vat_included>
				<vat_excluded>4.56</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4" count="1"/>
	</detail>
	<detail id="5" item_condition="New">
		<category>PCsAndLaptops</category>
		<product>
			<brand>HP</brand>
			<name>ProBook X360 435 G10</name>
			<specification>13.3FHD TS R7-7730U 2X16GB 1TB W11P 3/3/3</specification>
			<price>
				<vat_included>1778.21</vat_included>
				<vat_excluded>1494.30</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="0.4" count="12"/>
	</detail>
	<detail id="6" item_condition="New">
		<category>MobilePhones</category>
		<product>
			<brand>Samsung</brand>
			<name>Galaxy S26 12GB/256GB</name>
			<specification>Cobalt Violet</specification>
			<price>
				<vat_included>743.61</vat_included>
				<vat_excluded>624.88</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>52.05</vat_included>
				<vat_excluded>43.74</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.8" count="128"/>
	</detail>
	<detail id="7" item_condition="OpenBox">
		<category>Tablets</category>
		<product>
			<brand>Apple</brand>
			<name>iPad 11" 128GB</name>
			<specification>WiFi Silver 2025</specification>
			<price>
				<vat_included>499.27</vat_included>
				<vat_excluded>419.55</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>33.27</vat_included>
				<vat_excluded>27.97</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.8" count="0"/>
	</detail>
	<detail id="8" item_condition="Used">
		<category>Tablets</category>
		<product>
			<brand>Apple</brand>
			<name>iPad 11" 128GB</name>
			<specification>WiFi Silver 2025</specification>
			<price>
				<vat_included>499.27</vat_included>
				<vat_excluded>419.55</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.8" count="0"/>
	</detail>
	<detail id="9" item_condition="New">
		<category>Tablets</category>
		<product>
			<brand>Oukitel</brand>
			<name>RT8 6GB/256GB</name>
			<specification>Orange</specification>
			<price>
				<vat_included>411.33</vat_included>
				<vat_excluded>384.20</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="3.5" count="4"/>
	</detail>
	<detail id="10" item_condition="Used">
		<category>TV</category>
		<product>
			<brand>LG</brand>
			<name>27LX6TDGA StanbyME 2</name>
			<specification>27"</specification>
			<price>
				<vat_included>890.08</vat_included>
				<vat_excluded>747.97</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>23.29</vat_included>
				<vat_excluded>19.57</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="5" count="0"/>
	</detail>
	<detail id="11" item_condition="New">
		<category>MajorAppliances</category>
		<product>
			<brand>Xiaomi</brand>
			<name>Smart Air Purifier 4 Pro</name>
			<price>
				<vat_included>230.04</vat_included>
				<vat_excluded>193.31</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>13.02</vat_included>
				<vat_excluded>10.94</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.9" count="29"/>
	</detail>
	<detail id="12" item_condition="New">
		<category>Gaming</category>
		<product>
			<brand>HyperX</brand>
			<name>Cloud Earbuds III S</name>
			<specification>Red</specification>
			<price>
				<vat_included>65.03</vat_included>
				<vat_excluded>54.65</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>3.39</vat_included>
				<vat_excluded>2.84</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="0" count="0"/>
	</detail>
	<detail id="13" item_condition="New">
		<category>Gaming</category>
		<product>
			<brand>HyperX</brand>
			<name>Cloud Flight 2</name>
			<specification>Wireless Lavender Gaming Headset</specification>
			<price>
				<vat_included>139.93</vat_included>
				<vat_excluded>117.59</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>14.24</vat_included>
				<vat_excluded>11.97</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="0" count="0"/>
	</detail>
	<detail id="14" item_condition="OpenBox">
		<category>PCsAndLaptops</category>
		<product>
			<brand>HP</brand>
			<name>DeskJet 2910</name>
			<price>
				<vat_included>40.06</vat_included>
				<vat_excluded>33.66</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="3.7" count="0"/>
	</detail>
	<detail id="16" item_condition="New">
		<category>MobilePhones</category>
		<product>
			<brand>Google</brand>
			<name>Pixel 11 256GB</name>
			<specification>Frost</specification>
			<price>
				<vat_included>758.83</vat_included>
				<vat_excluded>637.67</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.2" count="0"/>
	</detail>
	<detail id="17" item_condition="Used">
		<category>MobilePhones</category>
		<product>
			<brand>Samsung</brand>
			<name>Galaxy S26 12GB/256GB</name>
			<specification>Cobalt Violet</specification>
			<price>
				<vat_included>770.75</vat_included>
				<vat_excluded>647.69</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="0.5" count="2"/>
	</detail>
</invoice>
"""

XML_SCENARIO_5 = """<?xml version="1.0" encoding="utf-8"?>
<invoice>
	<header>
		<invoice_number>INV-627819</invoice_number>
		<timestamp>2026-12-02T09:00:00Z</timestamp>
		<customer>ABC s.r.o.</customer>
		<vat_number>SK4563728911</vat_number>
		<payment_status>Paid</payment_status>
		<currency>EUR</currency>
		<total_price>
			<products>
				<vat_included>9761.32</vat_included>
				<vat_excluded>8214.22</vat_excluded>
			</products>
			<services>
				<vat_included>296.40</vat_included>
				<vat_excluded>296.40</vat_excluded>
			</services>
		</total_price>
		<transport>
			<company>gls</company>
			<country_code>SK</country_code>
		</transport>
	</header>
	<detail id="2" item_condition="OpenBox">
		<category>MajorAppliances</category>
		<product>
			<brand>Siguro</brand>
			<name>SmartCare Slim F710W</name>
			<price>
				<vat_included>308.23</vat_included>
				<vat_excluded>254.73</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>50.05</vat_included>
				<vat_excluded>42.07</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.7" count="0"/>
	</detail>
	<detail id="3" item_condition="OpenBox">
		<category>TV</category>
		<product>
			<brand>Samsung</brand>
			<name>The Frame QE32LS03C</name>
			<specification>32"</specification>
			<price>
				<vat_included>324.26</vat_included>
				<vat_excluded>272.48</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="0" count="0"/>
	</detail>
	<detail id="4" item_condition="Used">
		<category>Gaming</category>
		<product>
			<brand>Millennium</brand>
			<name>Arcade Neo</name>
			<specification>retro console</specification>
			<price>
				<vat_included>45.95</vat_included>
				<vat_excluded>38.61</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>5.01</vat_included>
				<vat_excluded>4.21</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4" count="1"/>
	</detail>
	<detail id="5" item_condition="New">
		<category>PCsAndLaptops</category>
		<product>
			<brand>HP</brand>
			<name>ProBook X360 435 G10</name>
			<specification>13.3FHD TS R7-7730U 2X16GB 1TB W11P 3/3/3</specification>
			<price>
				<vat_included>1639.79</vat_included>
				<vat_excluded>1377.98</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="0.4" count="12"/>
	</detail>
	<detail id="6" item_condition="New">
		<category>MobilePhones</category>
		<product>
			<brand>Samsung</brand>
			<name>Galaxy S26 12GB/256GB</name>
			<specification>Cobalt Violet</specification>
			<price>
				<vat_included>685.73</vat_included>
				<vat_excluded>576.24</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>48.00</vat_included>
				<vat_excluded>40.34</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.8" count="128"/>
	</detail>
	<detail id="7" item_condition="OpenBox">
		<category>Tablets</category>
		<product>
			<brand>Apple</brand>
			<name>iPad 11" 128GB</name>
			<specification>WiFi Silver 2025</specification>
			<price>
				<vat_included>460.41</vat_included>
				<vat_excluded>386.89</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>30.68</vat_included>
				<vat_excluded>25.79</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.8" count="0"/>
	</detail>
	<detail id="8" item_condition="Used">
		<category>Tablets</category>
		<product>
			<brand>Apple</brand>
			<name>iPad 11" 128GB</name>
			<specification>WiFi Silver 2025</specification>
			<price>
				<vat_included>460.41</vat_included>
				<vat_excluded>386.89</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.8" count="0"/>
	</detail>
	<detail id="9" item_condition="New">
		<category>Tablets</category>
		<product>
			<brand>Oukitel</brand>
			<name>RT8 6GB/256GB</name>
			<specification>Orange</specification>
			<price>
				<vat_included>379.31</vat_included>
				<vat_excluded>354.29</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="3.5" count="4"/>
	</detail>
	<detail id="10" item_condition="Used">
		<category>TV</category>
		<product>
			<brand>LG</brand>
			<name>27LX6TDGA StanbyME 2</name>
			<specification>27"</specification>
			<price>
				<vat_included>820.80</vat_included>
				<vat_excluded>689.75</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>21.48</vat_included>
				<vat_excluded>18.05</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="5" count="0"/>
	</detail>
	<detail id="11" item_condition="New">
		<category>MajorAppliances</category>
		<product>
			<brand>Xiaomi</brand>
			<name>Smart Air Purifier 4 Pro</name>
			<price>
				<vat_included>212.13</vat_included>
				<vat_excluded>178.26</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>12.01</vat_included>
				<vat_excluded>10.09</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.9" count="29"/>
	</detail>
	<detail id="12" item_condition="New">
		<category>Gaming</category>
		<product>
			<brand>HyperX</brand>
			<name>Cloud Earbuds III S</name>
			<specification>Red</specification>
			<price>
				<vat_included>59.97</vat_included>
				<vat_excluded>50.40</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>3.13</vat_included>
				<vat_excluded>2.62</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="0" count="0"/>
	</detail>
	<detail id="13" item_condition="New">
		<category>Gaming</category>
		<product>
			<brand>HyperX</brand>
			<name>Cloud Flight 2</name>
			<specification>Wireless Lavender Gaming Headset</specification>
			<price>
				<vat_included>129.04</vat_included>
				<vat_excluded>108.44</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>13.13</vat_included>
				<vat_excluded>11.04</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="0" count="0"/>
	</detail>
	<detail id="14" item_condition="OpenBox">
		<category>PCsAndLaptops</category>
		<product>
			<brand>HP</brand>
			<name>DeskJet 2910</name>
			<price>
				<vat_included>31.04</vat_included>
				<vat_excluded>67.00</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="3.7" count="0"/>
	</detail>
	<detail id="16" item_condition="New">
		<category>MobilePhones</category>
		<product>
			<brand>Google</brand>
			<name>Pixel 11 256GB</name>
			<specification>Frost</specification>
			<price>
				<vat_included>699.76</vat_included>
				<vat_excluded>588.03</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.2" count="0"/>
	</detail>
	<detail id="17" item_condition="Used">
		<category>MobilePhones</category>
		<product>
			<brand>Samsung</brand>
			<name>Galaxy S26 12GB/256GB</name>
			<specification>Cobalt Violet</specification>
			<price>
				<vat_included>597.27</vat_included>
				<vat_excluded>597.27</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="0.5" count="2"/>
	</detail>
	<detail id="18" item_condition="New">
		<category>MajorAppliances</category>
		<product>
			<brand>Xiaomi</brand>
			<name>Smart Air Purifier 4 Compact</name>
			<specification>230 m3/h, HEPA filter</specification>
			<price>
				<vat_included>89.78</vat_included>
				<vat_excluded>74.20</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>9.99</vat_included>
				<vat_excluded>8.26</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.6" count="183"/>
	</detail>
	<detail id="19" item_condition="New">
		<category>MobilePhones</category>
		<product>
			<brand>Samsung</brand>
			<name>Galaxy A56 8GB/256GB</name>
			<specification>Awesome Graphite 6.7-inch AMOLED, 5G</specification>
			<price>
				<vat_included>352.30</vat_included>
				<vat_excluded>291.16</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>14.99</vat_included>
				<vat_excluded>12.39</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.8" count="371"/>
	</detail>
	<detail id="20" item_condition="OpenBox">
		<category>PCsAndLaptops</category>
		<product>
			<brand>HP</brand>
			<name>LaserJet MFP M234dw</name>
			<specification>Monochrome laser multifunction printer, Wi-Fi</specification>
			<price>
				<vat_included>155.10</vat_included>
				<vat_excluded>128.18</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>7.99</vat_included>
				<vat_excluded>6.60</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.7" count="217"/>
	</detail>
	<detail id="21" item_condition="Used">
		<category>PCsAndLaptops</category>
		<product>
			<brand>HP</brand>
			<name>LaserJet M110w</name>
			<specification>Monochrome laser printer, Wi-Fi</specification>
			<price>
				<vat_included>97.95</vat_included>
				<vat_excluded>80.95</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>None</type>
			<price>
				<vat_included>0.00</vat_included>
				<vat_excluded>0.00</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.6" count="243"/>
	</detail>
	<detail id="22" item_condition="New">
		<category>MajorAppliances</category>
		<product>
			<brand>Xiaomi</brand>
			<name>Smart Air Purifier 4 Pro</name>
			<specification>500 m3/h, smart air purifier</specification>
			<price>
				<vat_included>215.92</vat_included>
				<vat_excluded>251.99</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>11.99</vat_included>
				<vat_excluded>9.91</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.6" count="118"/>
	</detail>
	<detail id="28" item_condition="New">
		<category>MobilePhones</category>
		<product>
			<brand>Samsung</brand>
			<name>Galaxy A57 5G 8GB/256GB</name>
			<specification> Icyblue, 6.7-inch AMOLED, 5G</specification>
			<price>
				<vat_included>469.11</vat_included>
				<vat_excluded>387.69</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>ExtendedWarranty</type>
			<price>
				<vat_included>16.52</vat_included>
				<vat_excluded>16.52</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="4.9" count="142"/>
	</detail>
	<detail id="29" item_condition="New">
		<category>PCsAndLaptops</category>
		<product>
			<brand>HP</brand>
			<name>ProBook 4 G1</name>
			<price>
				<vat_included>1362.34</vat_included>
				<vat_excluded>1144.82</vat_excluded>
			</price>
		</product>
		<additional_service>
			<type>Insurance</type>
			<price>
				<vat_included>105.33</vat_included>
				<vat_excluded>88.51</vat_excluded>
			</price>
		</additional_service>
		<customer_review score="0" count="0"/>
	</detail>
</invoice>
"""



# Description of XSD rules
XSD_STRUCTURE_RULES_HEADER = """
<!-- Few highlights from the XML Schema -->

<!-- Element <invoice_number> limited by REGEX -->
<xs:element name="invoice_number">
    <xs:simpleType>
        <xs:restriction base="xs:string">
            <xs:minLength value="10"/>
            <xs:maxLength value="10"/>
            <xs:pattern value="[I]{1}[N]{1}[V]{1}[-]{1}[0-9]{6}"/>
        </xs:restriction>
    </xs:simpleType>
</xs:element>

<!-- Element <vat_number> using patterns to follow VAT number rules per country -->
<xs:element name="vat_number">
    <xs:simpleType>
        <xs:restriction base="xs:string">
            <xs:minLength value="10"/>
            <xs:maxLength value="12"/>
            <xs:pattern value="ATU[0-9]{8}"/>
            <xs:pattern value="CZ[0-9]{8,10}"/>
            <xs:pattern value="DE[0-9]{9}"/>
            <xs:pattern value="PL[0-9]{10}"/>
            <xs:pattern value="SK[0-9]{10}"/>
        </xs:restriction>
    </xs:simpleType>
</xs:element>

<!-- Element <currency> using enumeration -->
<xs:element name="currency">
    <xs:simpleType>
        <xs:restriction base="xs:string">
            <xs:enumeration value="EUR"/>
            <xs:enumeration value="USD"/>
            <xs:enumeration value="CZK"/>
        </xs:restriction>
    </xs:simpleType>
</xs:element>

<!-- Element <company> using enumeration  -->
<xs:element name="company">
<xs:simpleType>
    <xs:restriction base="xs:string">
        <xs:enumeration value="dhl"/>
        <xs:enumeration value="fedex"/>
        <xs:enumeration value="gls"/>
        <xs:enumeration value="packeta"/>
        <xs:enumeration value="ups"/>
    </xs:restriction>
</xs:simpleType>
</xs:element>


<!-- Element <country_code> using enumeration  -->
<xs:element name="country_code">
    <xs:simpleType>
        <xs:restriction base="xs:string">
            <xs:enumeration value="AT"/>
            <xs:enumeration value="CZ"/>
            <xs:enumeration value="DE"/>
            <xs:enumeration value="PL"/>
            <xs:enumeration value="SK"/>
        </xs:restriction>
    </xs:simpleType>
</xs:element>
"""

XSD_STRUCTURE_RULES_DETAIL = """
<!-- Few highlights from the XML Schema -->

<!-- Element <detail> limited to 30 occurences max -->
<xs:element name="detail" maxOccurs="30">

<!-- Attribute @id is limited positiveInteger. Allowed numbers 1-30 only -->
<!-- Constrain set: to have only unique numbers n the attributes per XML -->
<xs:attribute name="id" use="required">
    <xs:simpleType>
        <xs:restriction base="xs:positiveInteger">
            <xs:minInclusive value="1"/>
            <xs:maxInclusive value="30"/>
        </xs:restriction>
    </xs:simpleType>
</xs:attribute>

<xs:unique name="unique_detail_id">
    <xs:selector xpath="detail"/>
    <xs:field xpath="@id"/>
</xs:unique>

<!-- Element <category> using enumeration to have list of allowed values -->
<xs:element name="category">
    <xs:simpleType>
        <xs:restriction base="xs:string">
            <xs:enumeration value="Gaming"/>
            <xs:enumeration value="Households"/>
            <xs:enumeration value="MajorAppliances"/>
            <xs:enumeration value="MobilePhones"/>
            <xs:enumeration value="PCsAndLaptops"/>
            <xs:enumeration value="Tablets"/>
            <xs:enumeration value="TV"/>
        </xs:restriction>
    </xs:simpleType>
</xs:element>
"""
                                      1 ;--------------------------------------------------------
                                      2 ; File Created by SDCC : free open source ISO C Compiler
                                      3 ; Version 4.6.0 #16555 (Mac OS X ppc)
                                      4 ;--------------------------------------------------------
                                      5 	.module bulkloop
                                      6 	
                                      7 	.optsdcc -mmcs51 --model-small
                                      8 ;--------------------------------------------------------
                                      9 ; Public variables in this module
                                     10 ;--------------------------------------------------------
                                     11 	.globl _handle_set_configuration
                                     12 	.globl _handle_get_configuration
                                     13 	.globl _handle_set_interface
                                     14 	.globl _handle_get_interface
                                     15 	.globl _handle_vendorcommand
                                     16 	.globl _handle_get_descriptor
                                     17 	.globl _main
                                     18 	.globl _handle_hispeed
                                     19 	.globl _handle_setupdata
                                     20 	.globl _ep_addr
                                     21 	.globl _printf
                                     22 	.globl _EIPX6
                                     23 	.globl _EIPX5
                                     24 	.globl _EIPX4
                                     25 	.globl _PI2C
                                     26 	.globl _PUSB
                                     27 	.globl _EIEX6
                                     28 	.globl _EIEX5
                                     29 	.globl _EIEX4
                                     30 	.globl _EI2C
                                     31 	.globl _EUSB
                                     32 	.globl _SMOD1
                                     33 	.globl _ERESI
                                     34 	.globl _RESI
                                     35 	.globl _INT6
                                     36 	.globl _CY
                                     37 	.globl _AC
                                     38 	.globl _F0
                                     39 	.globl _RS1
                                     40 	.globl _RS0
                                     41 	.globl _OV
                                     42 	.globl _FL
                                     43 	.globl _P
                                     44 	.globl _TF2
                                     45 	.globl _EXF2
                                     46 	.globl _RCLK
                                     47 	.globl _TCLK
                                     48 	.globl _EXEN2
                                     49 	.globl _TR2
                                     50 	.globl _C_T2
                                     51 	.globl _CP_RL2
                                     52 	.globl _SM01
                                     53 	.globl _SM11
                                     54 	.globl _SM21
                                     55 	.globl _REN1
                                     56 	.globl _TB81
                                     57 	.globl _RB81
                                     58 	.globl _TI1
                                     59 	.globl _RI1
                                     60 	.globl _PS1
                                     61 	.globl _PT2
                                     62 	.globl _PS0
                                     63 	.globl _PT1
                                     64 	.globl _PX1
                                     65 	.globl _PT0
                                     66 	.globl _PX0
                                     67 	.globl _PD7
                                     68 	.globl _PD6
                                     69 	.globl _PD5
                                     70 	.globl _PD4
                                     71 	.globl _PD3
                                     72 	.globl _PD2
                                     73 	.globl _PD1
                                     74 	.globl _PD0
                                     75 	.globl _EA
                                     76 	.globl _ES1
                                     77 	.globl _ET2
                                     78 	.globl _ES0
                                     79 	.globl _ET1
                                     80 	.globl _EX1
                                     81 	.globl _ET0
                                     82 	.globl _EX0
                                     83 	.globl _PC7
                                     84 	.globl _PC6
                                     85 	.globl _PC5
                                     86 	.globl _PC4
                                     87 	.globl _PC3
                                     88 	.globl _PC2
                                     89 	.globl _PC1
                                     90 	.globl _PC0
                                     91 	.globl _SM0
                                     92 	.globl _SM1
                                     93 	.globl _SM2
                                     94 	.globl _REN
                                     95 	.globl _TB8
                                     96 	.globl _RB8
                                     97 	.globl _TI
                                     98 	.globl _RI
                                     99 	.globl _PB7
                                    100 	.globl _PB6
                                    101 	.globl _PB5
                                    102 	.globl _PB4
                                    103 	.globl _PB3
                                    104 	.globl _PB2
                                    105 	.globl _PB1
                                    106 	.globl _PB0
                                    107 	.globl _TF1
                                    108 	.globl _TR1
                                    109 	.globl _TF0
                                    110 	.globl _TR0
                                    111 	.globl _IE1
                                    112 	.globl _IT1
                                    113 	.globl _IE0
                                    114 	.globl _IT0
                                    115 	.globl _PA7
                                    116 	.globl _PA6
                                    117 	.globl _PA5
                                    118 	.globl _PA4
                                    119 	.globl _PA3
                                    120 	.globl _PA2
                                    121 	.globl _PA1
                                    122 	.globl _PA0
                                    123 	.globl _EIP
                                    124 	.globl _B
                                    125 	.globl _EIE
                                    126 	.globl _ACC
                                    127 	.globl _EICON
                                    128 	.globl _PSW
                                    129 	.globl _TH2
                                    130 	.globl _TL2
                                    131 	.globl _RCAP2H
                                    132 	.globl _RCAP2L
                                    133 	.globl _T2CON
                                    134 	.globl _SBUF1
                                    135 	.globl _SCON1
                                    136 	.globl _GPIFSGLDATLNOX
                                    137 	.globl _GPIFSGLDATLX
                                    138 	.globl _GPIFSGLDATH
                                    139 	.globl _GPIFTRIG
                                    140 	.globl _EP01STAT
                                    141 	.globl _IP
                                    142 	.globl _OEE
                                    143 	.globl _OED
                                    144 	.globl _OEC
                                    145 	.globl _OEB
                                    146 	.globl _OEA
                                    147 	.globl _IOE
                                    148 	.globl _IOD
                                    149 	.globl _AUTOPTRSETUP
                                    150 	.globl _EP68FIFOFLGS
                                    151 	.globl _EP24FIFOFLGS
                                    152 	.globl _EP2468STAT
                                    153 	.globl _IE
                                    154 	.globl _INT4CLR
                                    155 	.globl _INT2CLR
                                    156 	.globl _IOC
                                    157 	.globl _AUTOPTRL2
                                    158 	.globl _AUTOPTRH2
                                    159 	.globl _AUTOPTRL1
                                    160 	.globl _AUTOPTRH1
                                    161 	.globl _SBUF0
                                    162 	.globl _SCON0
                                    163 	.globl __XPAGE
                                    164 	.globl _EXIF
                                    165 	.globl _IOB
                                    166 	.globl _CKCON
                                    167 	.globl _TH1
                                    168 	.globl _TH0
                                    169 	.globl _TL1
                                    170 	.globl _TL0
                                    171 	.globl _TMOD
                                    172 	.globl _TCON
                                    173 	.globl _PCON
                                    174 	.globl _DPS
                                    175 	.globl _DPH1
                                    176 	.globl _DPL1
                                    177 	.globl _DPH
                                    178 	.globl _DPL
                                    179 	.globl _SP
                                    180 	.globl _IOA
                                    181 	.globl _sofct
                                    182 	.globl _D5OFF
                                    183 	.globl _D5ON
                                    184 	.globl _D4OFF
                                    185 	.globl _D4ON
                                    186 	.globl _D3OFF
                                    187 	.globl _D3ON
                                    188 	.globl _D2OFF
                                    189 	.globl _D2ON
                                    190 	.globl _GPCR2
                                    191 	.globl _ECC2B2
                                    192 	.globl _ECC2B1
                                    193 	.globl _ECC2B0
                                    194 	.globl _ECC1B2
                                    195 	.globl _ECC1B1
                                    196 	.globl _ECC1B0
                                    197 	.globl _ECCRESET
                                    198 	.globl _ECCCFG
                                    199 	.globl _EP8FIFOBUF
                                    200 	.globl _EP6FIFOBUF
                                    201 	.globl _EP4FIFOBUF
                                    202 	.globl _EP2FIFOBUF
                                    203 	.globl _EP1INBUF
                                    204 	.globl _EP1OUTBUF
                                    205 	.globl _EP0BUF
                                    206 	.globl _UDMACRCQUAL
                                    207 	.globl _UDMACRCL
                                    208 	.globl _UDMACRCH
                                    209 	.globl _GPIFHOLDAMOUNT
                                    210 	.globl _FLOWSTBHPERIOD
                                    211 	.globl _FLOWSTBEDGE
                                    212 	.globl _FLOWSTB
                                    213 	.globl _FLOWHOLDOFF
                                    214 	.globl _FLOWEQ1CTL
                                    215 	.globl _FLOWEQ0CTL
                                    216 	.globl _FLOWLOGIC
                                    217 	.globl _FLOWSTATE
                                    218 	.globl _GPIFABORT
                                    219 	.globl _GPIFREADYSTAT
                                    220 	.globl _GPIFREADYCFG
                                    221 	.globl _XGPIFSGLDATLNOX
                                    222 	.globl _XGPIFSGLDATLX
                                    223 	.globl _XGPIFSGLDATH
                                    224 	.globl _EP8GPIFTRIG
                                    225 	.globl _EP8GPIFPFSTOP
                                    226 	.globl _EP8GPIFFLGSEL
                                    227 	.globl _EP6GPIFTRIG
                                    228 	.globl _EP6GPIFPFSTOP
                                    229 	.globl _EP6GPIFFLGSEL
                                    230 	.globl _EP4GPIFTRIG
                                    231 	.globl _EP4GPIFPFSTOP
                                    232 	.globl _EP4GPIFFLGSEL
                                    233 	.globl _EP2GPIFTRIG
                                    234 	.globl _EP2GPIFPFSTOP
                                    235 	.globl _EP2GPIFFLGSEL
                                    236 	.globl _GPIFTCB0
                                    237 	.globl _GPIFTCB1
                                    238 	.globl _GPIFTCB2
                                    239 	.globl _GPIFTCB3
                                    240 	.globl _GPIFADRL
                                    241 	.globl _GPIFADRH
                                    242 	.globl _GPIFCTLCFG
                                    243 	.globl _GPIFIDLECTL
                                    244 	.globl _GPIFIDLECS
                                    245 	.globl _GPIFWFSELECT
                                    246 	.globl _SETUPDAT
                                    247 	.globl _SUDPTRCTL
                                    248 	.globl _SUDPTRL
                                    249 	.globl _SUDPTRH
                                    250 	.globl _EP8FIFOBCL
                                    251 	.globl _EP8FIFOBCH
                                    252 	.globl _EP6FIFOBCL
                                    253 	.globl _EP6FIFOBCH
                                    254 	.globl _EP4FIFOBCL
                                    255 	.globl _EP4FIFOBCH
                                    256 	.globl _EP2FIFOBCL
                                    257 	.globl _EP2FIFOBCH
                                    258 	.globl _EP8FIFOFLGS
                                    259 	.globl _EP6FIFOFLGS
                                    260 	.globl _EP4FIFOFLGS
                                    261 	.globl _EP2FIFOFLGS
                                    262 	.globl _EP8CS
                                    263 	.globl _EP6CS
                                    264 	.globl _EP4CS
                                    265 	.globl _EP2CS
                                    266 	.globl _EP1INCS
                                    267 	.globl _EP1OUTCS
                                    268 	.globl _EP0CS
                                    269 	.globl _EP8BCL
                                    270 	.globl _EP8BCH
                                    271 	.globl _EP6BCL
                                    272 	.globl _EP6BCH
                                    273 	.globl _EP4BCL
                                    274 	.globl _EP4BCH
                                    275 	.globl _EP2BCL
                                    276 	.globl _EP2BCH
                                    277 	.globl _EP1INBC
                                    278 	.globl _EP1OUTBC
                                    279 	.globl _EP0BCL
                                    280 	.globl _EP0BCH
                                    281 	.globl _FNADDR
                                    282 	.globl _MICROFRAME
                                    283 	.globl _USBFRAMEL
                                    284 	.globl _USBFRAMEH
                                    285 	.globl _TOGCTL
                                    286 	.globl _WAKEUPCS
                                    287 	.globl _SUSPEND
                                    288 	.globl _USBCS
                                    289 	.globl _XAUTODAT2
                                    290 	.globl _XAUTODAT1
                                    291 	.globl _I2CTL
                                    292 	.globl _I2DAT
                                    293 	.globl _I2CS
                                    294 	.globl _PORTECFG
                                    295 	.globl _PORTCCFG
                                    296 	.globl _PORTACFG
                                    297 	.globl _INTSETUP
                                    298 	.globl _INT4IVEC
                                    299 	.globl _INT2IVEC
                                    300 	.globl _CLRERRCNT
                                    301 	.globl _ERRCNTLIM
                                    302 	.globl _USBERRIRQ
                                    303 	.globl _USBERRIE
                                    304 	.globl _GPIFIRQ
                                    305 	.globl _GPIFIE
                                    306 	.globl _EPIRQ
                                    307 	.globl _EPIE
                                    308 	.globl _USBIRQ
                                    309 	.globl _USBIE
                                    310 	.globl _NAKIRQ
                                    311 	.globl _NAKIE
                                    312 	.globl _IBNIRQ
                                    313 	.globl _IBNIE
                                    314 	.globl _EP8FIFOIRQ
                                    315 	.globl _EP8FIFOIE
                                    316 	.globl _EP6FIFOIRQ
                                    317 	.globl _EP6FIFOIE
                                    318 	.globl _EP4FIFOIRQ
                                    319 	.globl _EP4FIFOIE
                                    320 	.globl _EP2FIFOIRQ
                                    321 	.globl _EP2FIFOIE
                                    322 	.globl _OUTPKTEND
                                    323 	.globl _INPKTEND
                                    324 	.globl _EP8ISOINPKTS
                                    325 	.globl _EP6ISOINPKTS
                                    326 	.globl _EP4ISOINPKTS
                                    327 	.globl _EP2ISOINPKTS
                                    328 	.globl _EP8FIFOPFL
                                    329 	.globl _EP8FIFOPFH
                                    330 	.globl _EP6FIFOPFL
                                    331 	.globl _EP6FIFOPFH
                                    332 	.globl _EP4FIFOPFL
                                    333 	.globl _EP4FIFOPFH
                                    334 	.globl _EP2FIFOPFL
                                    335 	.globl _EP2FIFOPFH
                                    336 	.globl _EP8AUTOINLENL
                                    337 	.globl _EP8AUTOINLENH
                                    338 	.globl _EP6AUTOINLENL
                                    339 	.globl _EP6AUTOINLENH
                                    340 	.globl _EP4AUTOINLENL
                                    341 	.globl _EP4AUTOINLENH
                                    342 	.globl _EP2AUTOINLENL
                                    343 	.globl _EP2AUTOINLENH
                                    344 	.globl _EP8FIFOCFG
                                    345 	.globl _EP6FIFOCFG
                                    346 	.globl _EP4FIFOCFG
                                    347 	.globl _EP2FIFOCFG
                                    348 	.globl _EP8CFG
                                    349 	.globl _EP6CFG
                                    350 	.globl _EP4CFG
                                    351 	.globl _EP2CFG
                                    352 	.globl _EP1INCFG
                                    353 	.globl _EP1OUTCFG
                                    354 	.globl _REVCTL
                                    355 	.globl _REVID
                                    356 	.globl _FIFOPINPOLAR
                                    357 	.globl _UART230
                                    358 	.globl _BPADDRL
                                    359 	.globl _BPADDRH
                                    360 	.globl _BREAKPT
                                    361 	.globl _FIFORESET
                                    362 	.globl _PINFLAGSCD
                                    363 	.globl _PINFLAGSAB
                                    364 	.globl _IFCONFIG
                                    365 	.globl _CPUCS
                                    366 	.globl _UNIQID5
                                    367 	.globl _UNIQID4
                                    368 	.globl _UNIQID3
                                    369 	.globl _UNIQID2
                                    370 	.globl _UNIQID1
                                    371 	.globl _UNIQID0
                                    372 	.globl _RES_WAVEDATA_END
                                    373 	.globl _GPIF_WAVE_DATA
                                    374 	.globl _on5
                                    375 	.globl _on
                                    376 	.globl _got_sud
                                    377 	.globl _gotbuf
                                    378 	.globl _handle_set_interface_PARM_2
                                    379 	.globl _handle_get_interface_PARM_2
                                    380 	.globl _lcount
                                    381 	.globl _icount
                                    382 	.globl _bytes
                                    383 	.globl _sudav_isr
                                    384 	.globl _sof_isr
                                    385 	.globl _usbreset_isr
                                    386 	.globl _hispeed_isr
                                    387 ;--------------------------------------------------------
                                    388 ; special function registers
                                    389 ;--------------------------------------------------------
                                    390 	.area RSEG    (ABS,DATA)
      000000                        391 	.org 0x0000
                           000080   392 _IOA	=	0x0080
                           000081   393 _SP	=	0x0081
                           000082   394 _DPL	=	0x0082
                           000083   395 _DPH	=	0x0083
                           000084   396 _DPL1	=	0x0084
                           000085   397 _DPH1	=	0x0085
                           000086   398 _DPS	=	0x0086
                           000087   399 _PCON	=	0x0087
                           000088   400 _TCON	=	0x0088
                           000089   401 _TMOD	=	0x0089
                           00008A   402 _TL0	=	0x008a
                           00008B   403 _TL1	=	0x008b
                           00008C   404 _TH0	=	0x008c
                           00008D   405 _TH1	=	0x008d
                           00008E   406 _CKCON	=	0x008e
                           000090   407 _IOB	=	0x0090
                           000091   408 _EXIF	=	0x0091
                           000092   409 __XPAGE	=	0x0092
                           000098   410 _SCON0	=	0x0098
                           000099   411 _SBUF0	=	0x0099
                           00009A   412 _AUTOPTRH1	=	0x009a
                           00009B   413 _AUTOPTRL1	=	0x009b
                           00009D   414 _AUTOPTRH2	=	0x009d
                           00009E   415 _AUTOPTRL2	=	0x009e
                           0000A0   416 _IOC	=	0x00a0
                           0000A1   417 _INT2CLR	=	0x00a1
                           0000A2   418 _INT4CLR	=	0x00a2
                           0000A8   419 _IE	=	0x00a8
                           0000AA   420 _EP2468STAT	=	0x00aa
                           0000AB   421 _EP24FIFOFLGS	=	0x00ab
                           0000AC   422 _EP68FIFOFLGS	=	0x00ac
                           0000AF   423 _AUTOPTRSETUP	=	0x00af
                           0000B0   424 _IOD	=	0x00b0
                           0000B1   425 _IOE	=	0x00b1
                           0000B2   426 _OEA	=	0x00b2
                           0000B3   427 _OEB	=	0x00b3
                           0000B4   428 _OEC	=	0x00b4
                           0000B5   429 _OED	=	0x00b5
                           0000B6   430 _OEE	=	0x00b6
                           0000B8   431 _IP	=	0x00b8
                           0000BA   432 _EP01STAT	=	0x00ba
                           0000BB   433 _GPIFTRIG	=	0x00bb
                           0000BD   434 _GPIFSGLDATH	=	0x00bd
                           0000BE   435 _GPIFSGLDATLX	=	0x00be
                           0000BF   436 _GPIFSGLDATLNOX	=	0x00bf
                           0000C0   437 _SCON1	=	0x00c0
                           0000C1   438 _SBUF1	=	0x00c1
                           0000C8   439 _T2CON	=	0x00c8
                           0000CA   440 _RCAP2L	=	0x00ca
                           0000CB   441 _RCAP2H	=	0x00cb
                           0000CC   442 _TL2	=	0x00cc
                           0000CD   443 _TH2	=	0x00cd
                           0000D0   444 _PSW	=	0x00d0
                           0000D8   445 _EICON	=	0x00d8
                           0000E0   446 _ACC	=	0x00e0
                           0000E8   447 _EIE	=	0x00e8
                           0000F0   448 _B	=	0x00f0
                           0000F8   449 _EIP	=	0x00f8
                                    450 ;--------------------------------------------------------
                                    451 ; special function bits
                                    452 ;--------------------------------------------------------
                                    453 	.area RSEG    (ABS,DATA)
      000000                        454 	.org 0x0000
                           000080   455 _PA0	=	0x0080
                           000081   456 _PA1	=	0x0081
                           000082   457 _PA2	=	0x0082
                           000083   458 _PA3	=	0x0083
                           000084   459 _PA4	=	0x0084
                           000085   460 _PA5	=	0x0085
                           000086   461 _PA6	=	0x0086
                           000087   462 _PA7	=	0x0087
                           000088   463 _IT0	=	0x0088
                           000089   464 _IE0	=	0x0089
                           00008A   465 _IT1	=	0x008a
                           00008B   466 _IE1	=	0x008b
                           00008C   467 _TR0	=	0x008c
                           00008D   468 _TF0	=	0x008d
                           00008E   469 _TR1	=	0x008e
                           00008F   470 _TF1	=	0x008f
                           000090   471 _PB0	=	0x0090
                           000091   472 _PB1	=	0x0091
                           000092   473 _PB2	=	0x0092
                           000093   474 _PB3	=	0x0093
                           000094   475 _PB4	=	0x0094
                           000095   476 _PB5	=	0x0095
                           000096   477 _PB6	=	0x0096
                           000097   478 _PB7	=	0x0097
                           000098   479 _RI	=	0x0098
                           000099   480 _TI	=	0x0099
                           00009A   481 _RB8	=	0x009a
                           00009B   482 _TB8	=	0x009b
                           00009C   483 _REN	=	0x009c
                           00009D   484 _SM2	=	0x009d
                           00009E   485 _SM1	=	0x009e
                           00009F   486 _SM0	=	0x009f
                           0000A0   487 _PC0	=	0x00a0
                           0000A1   488 _PC1	=	0x00a1
                           0000A2   489 _PC2	=	0x00a2
                           0000A3   490 _PC3	=	0x00a3
                           0000A4   491 _PC4	=	0x00a4
                           0000A5   492 _PC5	=	0x00a5
                           0000A6   493 _PC6	=	0x00a6
                           0000A7   494 _PC7	=	0x00a7
                           0000A8   495 _EX0	=	0x00a8
                           0000A9   496 _ET0	=	0x00a9
                           0000AA   497 _EX1	=	0x00aa
                           0000AB   498 _ET1	=	0x00ab
                           0000AC   499 _ES0	=	0x00ac
                           0000AD   500 _ET2	=	0x00ad
                           0000AE   501 _ES1	=	0x00ae
                           0000AF   502 _EA	=	0x00af
                           0000B0   503 _PD0	=	0x00b0
                           0000B1   504 _PD1	=	0x00b1
                           0000B2   505 _PD2	=	0x00b2
                           0000B3   506 _PD3	=	0x00b3
                           0000B4   507 _PD4	=	0x00b4
                           0000B5   508 _PD5	=	0x00b5
                           0000B6   509 _PD6	=	0x00b6
                           0000B7   510 _PD7	=	0x00b7
                           0000B8   511 _PX0	=	0x00b8
                           0000B9   512 _PT0	=	0x00b9
                           0000BA   513 _PX1	=	0x00ba
                           0000BB   514 _PT1	=	0x00bb
                           0000BC   515 _PS0	=	0x00bc
                           0000BD   516 _PT2	=	0x00bd
                           0000BE   517 _PS1	=	0x00be
                           0000C0   518 _RI1	=	0x00c0
                           0000C1   519 _TI1	=	0x00c1
                           0000C2   520 _RB81	=	0x00c2
                           0000C3   521 _TB81	=	0x00c3
                           0000C4   522 _REN1	=	0x00c4
                           0000C5   523 _SM21	=	0x00c5
                           0000C6   524 _SM11	=	0x00c6
                           0000C7   525 _SM01	=	0x00c7
                           0000C8   526 _CP_RL2	=	0x00c8
                           0000C9   527 _C_T2	=	0x00c9
                           0000CA   528 _TR2	=	0x00ca
                           0000CB   529 _EXEN2	=	0x00cb
                           0000CC   530 _TCLK	=	0x00cc
                           0000CD   531 _RCLK	=	0x00cd
                           0000CE   532 _EXF2	=	0x00ce
                           0000CF   533 _TF2	=	0x00cf
                           0000D0   534 _P	=	0x00d0
                           0000D1   535 _FL	=	0x00d1
                           0000D2   536 _OV	=	0x00d2
                           0000D3   537 _RS0	=	0x00d3
                           0000D4   538 _RS1	=	0x00d4
                           0000D5   539 _F0	=	0x00d5
                           0000D6   540 _AC	=	0x00d6
                           0000D7   541 _CY	=	0x00d7
                           0000DB   542 _INT6	=	0x00db
                           0000DC   543 _RESI	=	0x00dc
                           0000DD   544 _ERESI	=	0x00dd
                           0000DF   545 _SMOD1	=	0x00df
                           0000E8   546 _EUSB	=	0x00e8
                           0000E9   547 _EI2C	=	0x00e9
                           0000EA   548 _EIEX4	=	0x00ea
                           0000EB   549 _EIEX5	=	0x00eb
                           0000EC   550 _EIEX6	=	0x00ec
                           0000F8   551 _PUSB	=	0x00f8
                           0000F9   552 _PI2C	=	0x00f9
                           0000FA   553 _EIPX4	=	0x00fa
                           0000FB   554 _EIPX5	=	0x00fb
                           0000FC   555 _EIPX6	=	0x00fc
                                    556 ;--------------------------------------------------------
                                    557 ; overlayable register banks
                                    558 ;--------------------------------------------------------
                                    559 	.area REG_BANK_0	(REL,OVR,DATA)
      000000                        560 	.ds 8
                                    561 	.area REG_BANK_1	(REL,OVR,DATA)
      000008                        562 	.ds 8
                                    563 ;--------------------------------------------------------
                                    564 ; overlayable bit register bank
                                    565 ;--------------------------------------------------------
                                    566 	.area BIT_BANK	(REL,OVR,DATA)
      000021                        567 bits:
      000021                        568 	.ds 1
                           008000   569 	b0 = bits[0]
                           008100   570 	b1 = bits[1]
                           008200   571 	b2 = bits[2]
                           008300   572 	b3 = bits[3]
                           008400   573 	b4 = bits[4]
                           008500   574 	b5 = bits[5]
                           008600   575 	b6 = bits[6]
                           008700   576 	b7 = bits[7]
                                    577 ;--------------------------------------------------------
                                    578 ; internal ram data
                                    579 ;--------------------------------------------------------
                                    580 	.area DSEG    (DATA)
      000010                        581 _bytes::
      000010                        582 	.ds 2
      000012                        583 _icount::
      000012                        584 	.ds 1
      000013                        585 _lcount::
      000013                        586 	.ds 4
      000017                        587 _handle_get_interface_PARM_2:
      000017                        588 	.ds 3
      00001A                        589 _handle_set_interface_PARM_2:
      00001A                        590 	.ds 1
                                    591 ;--------------------------------------------------------
                                    592 ; overlayable items in internal ram
                                    593 ;--------------------------------------------------------
                                    594 	.area	OSEG    (OVR,DATA)
                                    595 ;--------------------------------------------------------
                                    596 ; Stack segment in internal ram
                                    597 ;--------------------------------------------------------
                                    598 	.area SSEG
      00005F                        599 __start__stack:
      00005F                        600 	.ds	1
                                    601 
                                    602 ;--------------------------------------------------------
                                    603 ; indirectly addressable internal ram data
                                    604 ;--------------------------------------------------------
                                    605 	.area ISEG    (DATA)
                                    606 ;--------------------------------------------------------
                                    607 ; absolute internal ram data
                                    608 ;--------------------------------------------------------
                                    609 	.area IABS    (ABS,DATA)
                                    610 	.area IABS    (ABS,DATA)
                                    611 ;--------------------------------------------------------
                                    612 ; bit data
                                    613 ;--------------------------------------------------------
                                    614 	.area BSEG    (BIT)
      000000                        615 _gotbuf::
      000000                        616 	.ds 1
      000001                        617 _got_sud::
      000001                        618 	.ds 1
      000002                        619 _on::
      000002                        620 	.ds 1
      000003                        621 _on5::
      000003                        622 	.ds 1
                                    623 ;--------------------------------------------------------
                                    624 ; paged external ram data
                                    625 ;--------------------------------------------------------
                                    626 	.area PSEG    (PAG,XDATA)
                                    627 ;--------------------------------------------------------
                                    628 ; uninitialized external ram data
                                    629 ;--------------------------------------------------------
                                    630 	.area XSEG    (XDATA)
                           00E400   631 _GPIF_WAVE_DATA	=	0xe400
                           00E480   632 _RES_WAVEDATA_END	=	0xe480
                           00E507   633 _UNIQID0	=	0xe507
                           00E508   634 _UNIQID1	=	0xe508
                           00E509   635 _UNIQID2	=	0xe509
                           00E50A   636 _UNIQID3	=	0xe50a
                           00E50B   637 _UNIQID4	=	0xe50b
                           00E50C   638 _UNIQID5	=	0xe50c
                           00E600   639 _CPUCS	=	0xe600
                           00E601   640 _IFCONFIG	=	0xe601
                           00E602   641 _PINFLAGSAB	=	0xe602
                           00E603   642 _PINFLAGSCD	=	0xe603
                           00E604   643 _FIFORESET	=	0xe604
                           00E605   644 _BREAKPT	=	0xe605
                           00E606   645 _BPADDRH	=	0xe606
                           00E607   646 _BPADDRL	=	0xe607
                           00E608   647 _UART230	=	0xe608
                           00E609   648 _FIFOPINPOLAR	=	0xe609
                           00E60A   649 _REVID	=	0xe60a
                           00E60B   650 _REVCTL	=	0xe60b
                           00E610   651 _EP1OUTCFG	=	0xe610
                           00E611   652 _EP1INCFG	=	0xe611
                           00E612   653 _EP2CFG	=	0xe612
                           00E613   654 _EP4CFG	=	0xe613
                           00E614   655 _EP6CFG	=	0xe614
                           00E615   656 _EP8CFG	=	0xe615
                           00E618   657 _EP2FIFOCFG	=	0xe618
                           00E619   658 _EP4FIFOCFG	=	0xe619
                           00E61A   659 _EP6FIFOCFG	=	0xe61a
                           00E61B   660 _EP8FIFOCFG	=	0xe61b
                           00E620   661 _EP2AUTOINLENH	=	0xe620
                           00E621   662 _EP2AUTOINLENL	=	0xe621
                           00E622   663 _EP4AUTOINLENH	=	0xe622
                           00E623   664 _EP4AUTOINLENL	=	0xe623
                           00E624   665 _EP6AUTOINLENH	=	0xe624
                           00E625   666 _EP6AUTOINLENL	=	0xe625
                           00E626   667 _EP8AUTOINLENH	=	0xe626
                           00E627   668 _EP8AUTOINLENL	=	0xe627
                           00E630   669 _EP2FIFOPFH	=	0xe630
                           00E631   670 _EP2FIFOPFL	=	0xe631
                           00E632   671 _EP4FIFOPFH	=	0xe632
                           00E633   672 _EP4FIFOPFL	=	0xe633
                           00E634   673 _EP6FIFOPFH	=	0xe634
                           00E635   674 _EP6FIFOPFL	=	0xe635
                           00E636   675 _EP8FIFOPFH	=	0xe636
                           00E637   676 _EP8FIFOPFL	=	0xe637
                           00E640   677 _EP2ISOINPKTS	=	0xe640
                           00E641   678 _EP4ISOINPKTS	=	0xe641
                           00E642   679 _EP6ISOINPKTS	=	0xe642
                           00E643   680 _EP8ISOINPKTS	=	0xe643
                           00E648   681 _INPKTEND	=	0xe648
                           00E649   682 _OUTPKTEND	=	0xe649
                           00E650   683 _EP2FIFOIE	=	0xe650
                           00E651   684 _EP2FIFOIRQ	=	0xe651
                           00E652   685 _EP4FIFOIE	=	0xe652
                           00E653   686 _EP4FIFOIRQ	=	0xe653
                           00E654   687 _EP6FIFOIE	=	0xe654
                           00E655   688 _EP6FIFOIRQ	=	0xe655
                           00E656   689 _EP8FIFOIE	=	0xe656
                           00E657   690 _EP8FIFOIRQ	=	0xe657
                           00E658   691 _IBNIE	=	0xe658
                           00E659   692 _IBNIRQ	=	0xe659
                           00E65A   693 _NAKIE	=	0xe65a
                           00E65B   694 _NAKIRQ	=	0xe65b
                           00E65C   695 _USBIE	=	0xe65c
                           00E65D   696 _USBIRQ	=	0xe65d
                           00E65E   697 _EPIE	=	0xe65e
                           00E65F   698 _EPIRQ	=	0xe65f
                           00E660   699 _GPIFIE	=	0xe660
                           00E661   700 _GPIFIRQ	=	0xe661
                           00E662   701 _USBERRIE	=	0xe662
                           00E663   702 _USBERRIRQ	=	0xe663
                           00E664   703 _ERRCNTLIM	=	0xe664
                           00E665   704 _CLRERRCNT	=	0xe665
                           00E666   705 _INT2IVEC	=	0xe666
                           00E667   706 _INT4IVEC	=	0xe667
                           00E668   707 _INTSETUP	=	0xe668
                           00E670   708 _PORTACFG	=	0xe670
                           00E671   709 _PORTCCFG	=	0xe671
                           00E672   710 _PORTECFG	=	0xe672
                           00E678   711 _I2CS	=	0xe678
                           00E679   712 _I2DAT	=	0xe679
                           00E67A   713 _I2CTL	=	0xe67a
                           00E67B   714 _XAUTODAT1	=	0xe67b
                           00E67C   715 _XAUTODAT2	=	0xe67c
                           00E680   716 _USBCS	=	0xe680
                           00E681   717 _SUSPEND	=	0xe681
                           00E682   718 _WAKEUPCS	=	0xe682
                           00E683   719 _TOGCTL	=	0xe683
                           00E684   720 _USBFRAMEH	=	0xe684
                           00E685   721 _USBFRAMEL	=	0xe685
                           00E686   722 _MICROFRAME	=	0xe686
                           00E687   723 _FNADDR	=	0xe687
                           00E68A   724 _EP0BCH	=	0xe68a
                           00E68B   725 _EP0BCL	=	0xe68b
                           00E68D   726 _EP1OUTBC	=	0xe68d
                           00E68F   727 _EP1INBC	=	0xe68f
                           00E690   728 _EP2BCH	=	0xe690
                           00E691   729 _EP2BCL	=	0xe691
                           00E694   730 _EP4BCH	=	0xe694
                           00E695   731 _EP4BCL	=	0xe695
                           00E698   732 _EP6BCH	=	0xe698
                           00E699   733 _EP6BCL	=	0xe699
                           00E69C   734 _EP8BCH	=	0xe69c
                           00E69D   735 _EP8BCL	=	0xe69d
                           00E6A0   736 _EP0CS	=	0xe6a0
                           00E6A1   737 _EP1OUTCS	=	0xe6a1
                           00E6A2   738 _EP1INCS	=	0xe6a2
                           00E6A3   739 _EP2CS	=	0xe6a3
                           00E6A4   740 _EP4CS	=	0xe6a4
                           00E6A5   741 _EP6CS	=	0xe6a5
                           00E6A6   742 _EP8CS	=	0xe6a6
                           00E6A7   743 _EP2FIFOFLGS	=	0xe6a7
                           00E6A8   744 _EP4FIFOFLGS	=	0xe6a8
                           00E6A9   745 _EP6FIFOFLGS	=	0xe6a9
                           00E6AA   746 _EP8FIFOFLGS	=	0xe6aa
                           00E6AB   747 _EP2FIFOBCH	=	0xe6ab
                           00E6AC   748 _EP2FIFOBCL	=	0xe6ac
                           00E6AD   749 _EP4FIFOBCH	=	0xe6ad
                           00E6AE   750 _EP4FIFOBCL	=	0xe6ae
                           00E6AF   751 _EP6FIFOBCH	=	0xe6af
                           00E6B0   752 _EP6FIFOBCL	=	0xe6b0
                           00E6B1   753 _EP8FIFOBCH	=	0xe6b1
                           00E6B2   754 _EP8FIFOBCL	=	0xe6b2
                           00E6B3   755 _SUDPTRH	=	0xe6b3
                           00E6B4   756 _SUDPTRL	=	0xe6b4
                           00E6B5   757 _SUDPTRCTL	=	0xe6b5
                           00E6B8   758 _SETUPDAT	=	0xe6b8
                           00E6C0   759 _GPIFWFSELECT	=	0xe6c0
                           00E6C1   760 _GPIFIDLECS	=	0xe6c1
                           00E6C2   761 _GPIFIDLECTL	=	0xe6c2
                           00E6C3   762 _GPIFCTLCFG	=	0xe6c3
                           00E6C4   763 _GPIFADRH	=	0xe6c4
                           00E6C5   764 _GPIFADRL	=	0xe6c5
                           00E6CE   765 _GPIFTCB3	=	0xe6ce
                           00E6CF   766 _GPIFTCB2	=	0xe6cf
                           00E6D0   767 _GPIFTCB1	=	0xe6d0
                           00E6D1   768 _GPIFTCB0	=	0xe6d1
                           00E6D2   769 _EP2GPIFFLGSEL	=	0xe6d2
                           00E6D3   770 _EP2GPIFPFSTOP	=	0xe6d3
                           00E6D4   771 _EP2GPIFTRIG	=	0xe6d4
                           00E6DA   772 _EP4GPIFFLGSEL	=	0xe6da
                           00E6DB   773 _EP4GPIFPFSTOP	=	0xe6db
                           00E6DC   774 _EP4GPIFTRIG	=	0xe6dc
                           00E6E2   775 _EP6GPIFFLGSEL	=	0xe6e2
                           00E6E3   776 _EP6GPIFPFSTOP	=	0xe6e3
                           00E6E4   777 _EP6GPIFTRIG	=	0xe6e4
                           00E6EA   778 _EP8GPIFFLGSEL	=	0xe6ea
                           00E6EB   779 _EP8GPIFPFSTOP	=	0xe6eb
                           00E6EC   780 _EP8GPIFTRIG	=	0xe6ec
                           00E6F0   781 _XGPIFSGLDATH	=	0xe6f0
                           00E6F1   782 _XGPIFSGLDATLX	=	0xe6f1
                           00E6F2   783 _XGPIFSGLDATLNOX	=	0xe6f2
                           00E6F3   784 _GPIFREADYCFG	=	0xe6f3
                           00E6F4   785 _GPIFREADYSTAT	=	0xe6f4
                           00E6F5   786 _GPIFABORT	=	0xe6f5
                           00E6C6   787 _FLOWSTATE	=	0xe6c6
                           00E6C7   788 _FLOWLOGIC	=	0xe6c7
                           00E6C8   789 _FLOWEQ0CTL	=	0xe6c8
                           00E6C9   790 _FLOWEQ1CTL	=	0xe6c9
                           00E6CA   791 _FLOWHOLDOFF	=	0xe6ca
                           00E6CB   792 _FLOWSTB	=	0xe6cb
                           00E6CC   793 _FLOWSTBEDGE	=	0xe6cc
                           00E6CD   794 _FLOWSTBHPERIOD	=	0xe6cd
                           00E60C   795 _GPIFHOLDAMOUNT	=	0xe60c
                           00E67D   796 _UDMACRCH	=	0xe67d
                           00E67E   797 _UDMACRCL	=	0xe67e
                           00E67F   798 _UDMACRCQUAL	=	0xe67f
                           00E740   799 _EP0BUF	=	0xe740
                           00E780   800 _EP1OUTBUF	=	0xe780
                           00E7C0   801 _EP1INBUF	=	0xe7c0
                           00F000   802 _EP2FIFOBUF	=	0xf000
                           00F400   803 _EP4FIFOBUF	=	0xf400
                           00F800   804 _EP6FIFOBUF	=	0xf800
                           00FC00   805 _EP8FIFOBUF	=	0xfc00
                           00E628   806 _ECCCFG	=	0xe628
                           00E629   807 _ECCRESET	=	0xe629
                           00E62A   808 _ECC1B0	=	0xe62a
                           00E62B   809 _ECC1B1	=	0xe62b
                           00E62C   810 _ECC1B2	=	0xe62c
                           00E62D   811 _ECC2B0	=	0xe62d
                           00E62E   812 _ECC2B1	=	0xe62e
                           00E62F   813 _ECC2B2	=	0xe62f
                           00E50D   814 _GPCR2	=	0xe50d
                           008800   815 _D2ON	=	0x8800
                           008000   816 _D2OFF	=	0x8000
                           009800   817 _D3ON	=	0x9800
                           009000   818 _D3OFF	=	0x9000
                           00A800   819 _D4ON	=	0xa800
                           00A000   820 _D4OFF	=	0xa000
                           00B800   821 _D5ON	=	0xb800
                           00B000   822 _D5OFF	=	0xb000
                                    823 ;--------------------------------------------------------
                                    824 ; absolute external ram data
                                    825 ;--------------------------------------------------------
                                    826 	.area XABS    (ABS,XDATA)
                                    827 ;--------------------------------------------------------
                                    828 ; initialized external ram data
                                    829 ;--------------------------------------------------------
                                    830 	.area XISEG   (XDATA)
      003C00                        831 _sofct::
      003C00                        832 	.ds 2
                                    833 	.area HOME    (CODE)
                                    834 	.area GSINIT0 (CODE)
                                    835 	.area GSINIT1 (CODE)
                                    836 	.area GSINIT2 (CODE)
                                    837 	.area GSINIT3 (CODE)
                                    838 	.area GSINIT4 (CODE)
                                    839 	.area GSINIT5 (CODE)
                                    840 	.area GSINIT  (CODE)
                                    841 	.area GSFINAL (CODE)
                                    842 	.area CSEG    (CODE)
                                    843 ;--------------------------------------------------------
                                    844 ; interrupt vector
                                    845 ;--------------------------------------------------------
                                    846 	.area HOME    (CODE)
      000000                        847 __interrupt_vect:
      000000 02 00 C8         [24]  848 	ljmp	__sdcc_gsinit_startup
      000003 32               [24]  849 	reti
      000004                        850 	.ds	7
      00000B 32               [24]  851 	reti
      00000C                        852 	.ds	7
      000013 32               [24]  853 	reti
      000014                        854 	.ds	7
      00001B 32               [24]  855 	reti
      00001C                        856 	.ds	7
      000023 32               [24]  857 	reti
      000024                        858 	.ds	7
      00002B 32               [24]  859 	reti
      00002C                        860 	.ds	7
      000033 32               [24]  861 	reti
      000034                        862 	.ds	7
      00003B 32               [24]  863 	reti
      00003C                        864 	.ds	7
      000043 02 3F 00         [24]  865 	ljmp	_usb_isr
      000046                        866 	.ds	5
      00004B 32               [24]  867 	reti
      00004C                        868 	.ds	7
      000053 02 3F 00         [24]  869 	ljmp	_gpif_isr
                                    870 ; restartable atomic support routines
      000056                        871 	.ds	2
      000058                        872 sdcc_atomic_exchange_rollback_start::
      000058 00               [12]  873 	nop
      000059 00               [12]  874 	nop
      00005A                        875 sdcc_atomic_exchange_pdata_impl:
      00005A E2               [24]  876 	movx	a, @r0
      00005B FB               [12]  877 	mov	r3, a
      00005C EA               [12]  878 	mov	a, r2
      00005D F2               [24]  879 	movx	@r0, a
      00005E 80 2C            [24]  880 	sjmp	sdcc_atomic_exchange_exit
      000060 00               [12]  881 	nop
      000061 00               [12]  882 	nop
      000062                        883 sdcc_atomic_exchange_xdata_impl:
      000062 E0               [24]  884 	movx	a, @dptr
      000063 FB               [12]  885 	mov	r3, a
      000064 EA               [12]  886 	mov	a, r2
      000065 F0               [24]  887 	movx	@dptr, a
      000066 80 24            [24]  888 	sjmp	sdcc_atomic_exchange_exit
      000068                        889 sdcc_atomic_compare_exchange_idata_impl:
      000068 E6               [12]  890 	mov	a, @r0
      000069 B5 02 02         [24]  891 	cjne	a, ar2, .+#5
      00006C EB               [12]  892 	mov	a, r3
      00006D F6               [12]  893 	mov	@r0, a
      00006E 22               [24]  894 	ret
      00006F 00               [12]  895 	nop
      000070                        896 sdcc_atomic_compare_exchange_pdata_impl:
      000070 E2               [24]  897 	movx	a, @r0
      000071 B5 02 02         [24]  898 	cjne	a, ar2, .+#5
      000074 EB               [12]  899 	mov	a, r3
      000075 F2               [24]  900 	movx	@r0, a
      000076 22               [24]  901 	ret
      000077 00               [12]  902 	nop
      000078                        903 sdcc_atomic_compare_exchange_xdata_impl:
      000078 E0               [24]  904 	movx	a, @dptr
      000079 B5 02 02         [24]  905 	cjne	a, ar2, .+#5
      00007C EB               [12]  906 	mov	a, r3
      00007D F0               [24]  907 	movx	@dptr, a
      00007E 22               [24]  908 	ret
      00007F                        909 sdcc_atomic_exchange_rollback_end::
                                    910 
      00007F                        911 sdcc_atomic_exchange_gptr_impl::
      00007F 30 F6 E0         [24]  912 	jnb	b.6, sdcc_atomic_exchange_xdata_impl
      000082 A8 82            [24]  913 	mov	r0, dpl
      000084 20 F5 D3         [24]  914 	jb	b.5, sdcc_atomic_exchange_pdata_impl
      000087                        915 sdcc_atomic_exchange_idata_impl:
      000087 EA               [12]  916 	mov	a, r2
      000088 C6               [12]  917 	xch	a, @r0
      000089 F5 82            [12]  918 	mov	dpl, a
      00008B 22               [24]  919 	ret
      00008C                        920 sdcc_atomic_exchange_exit:
      00008C 8B 82            [24]  921 	mov	dpl, r3
      00008E 22               [24]  922 	ret
      00008F                        923 sdcc_atomic_compare_exchange_gptr_impl::
      00008F 30 F6 E6         [24]  924 	jnb	b.6, sdcc_atomic_compare_exchange_xdata_impl
      000092 A8 82            [24]  925 	mov	r0, dpl
      000094 20 F5 D9         [24]  926 	jb	b.5, sdcc_atomic_compare_exchange_pdata_impl
      000097 80 CF            [24]  927 	sjmp	sdcc_atomic_compare_exchange_idata_impl
                                    928 ;--------------------------------------------------------
                                    929 ; global & static initialisations
                                    930 ;--------------------------------------------------------
                                    931 	.area HOME    (CODE)
                                    932 	.area GSINIT  (CODE)
                                    933 	.area GSFINAL (CODE)
                                    934 	.area GSINIT  (CODE)
                                    935 	.globl __sdcc_gsinit_startup
                                    936 	.globl __sdcc_program_startup
                                    937 	.globl __start__stack
                                    938 	.globl __mcs51_genXINIT
                                    939 	.globl __mcs51_genXRAMCLEAR
                                    940 	.globl __mcs51_genRAMCLEAR
                                    941 	.area GSFINAL (CODE)
      000133 02 00 99         [24]  942 	ljmp	__sdcc_program_startup
                                    943 ;--------------------------------------------------------
                                    944 ; Home
                                    945 ;--------------------------------------------------------
                                    946 	.area HOME    (CODE)
                                    947 	.area HOME    (CODE)
      000099                        948 __sdcc_program_startup:
      000099 12 01 D7         [24]  949 	lcall	_main
      00009C                        950 __sdcc_program_exit:
      00009C 80 FE            [24]  951 	sjmp	.
                                    952 ;	return from main will return to caller
                                    953 ;--------------------------------------------------------
                                    954 ; code
                                    955 ;--------------------------------------------------------
                                    956 	.area CSEG    (CODE)
                                    957 ;------------------------------------------------------------
                                    958 ;Allocation info for local variables in function 'Initialize'
                                    959 ;------------------------------------------------------------
                                    960 ;	build/../bulkloop.c:31: static void Initialize(void)
                                    961 ;	-----------------------------------------
                                    962 ;	 function Initialize
                                    963 ;	-----------------------------------------
      000136                        964 _Initialize:
                           000007   965 	ar7 = 0x07
                           000006   966 	ar6 = 0x06
                           000005   967 	ar5 = 0x05
                           000004   968 	ar4 = 0x04
                           000003   969 	ar3 = 0x03
                           000002   970 	ar2 = 0x02
                           000001   971 	ar1 = 0x01
                           000000   972 	ar0 = 0x00
                                    973 ;	build/../bulkloop.c:33: CPUCS = 0x12;  // 48MHz, output to CLKOUT signal enabled.
      000136 90 E6 00         [24]  974 	mov	dptr,#_CPUCS
      000139 74 12            [12]  975 	mov	a,#0x12
      00013B F0               [24]  976 	movx	@dptr,a
                                    977 ;	build/../bulkloop.c:37: IFCONFIG = 0xE3;  SYNCDELAY;  //11100011
      00013C 90 E6 01         [24]  978 	mov	dptr,#_IFCONFIG
      00013F 74 E3            [12]  979 	mov	a,#0xe3
      000141 F0               [24]  980 	movx	@dptr,a
      000142 00               [12]  981 	nop	
      000143 00               [12]  982 	nop	
      000144 00               [12]  983 	nop	
      000145 00               [12]  984 	nop	
                                    985 ;	build/../bulkloop.c:38: REVCTL = 0x03;    SYNCDELAY;  // See TRM...
      000146 90 E6 0B         [24]  986 	mov	dptr,#_REVCTL
      000149 74 03            [12]  987 	mov	a,#0x03
      00014B F0               [24]  988 	movx	@dptr,a
      00014C 00               [12]  989 	nop	
      00014D 00               [12]  990 	nop	
      00014E 00               [12]  991 	nop	
      00014F 00               [12]  992 	nop	
                                    993 ;	build/../bulkloop.c:41: EP6CFG = 0xe0;  SYNCDELAY;
      000150 90 E6 14         [24]  994 	mov	dptr,#_EP6CFG
      000153 74 E0            [12]  995 	mov	a,#0xe0
      000155 F0               [24]  996 	movx	@dptr,a
      000156 00               [12]  997 	nop	
      000157 00               [12]  998 	nop	
      000158 00               [12]  999 	nop	
      000159 00               [12] 1000 	nop	
                                   1001 ;	build/../bulkloop.c:43: EP2CFG = 0xA2; SYNCDELAY; //10100010
      00015A 90 E6 12         [24] 1002 	mov	dptr,#_EP2CFG
      00015D 74 A2            [12] 1003 	mov	a,#0xa2
      00015F F0               [24] 1004 	movx	@dptr,a
      000160 00               [12] 1005 	nop	
      000161 00               [12] 1006 	nop	
      000162 00               [12] 1007 	nop	
      000163 00               [12] 1008 	nop	
                                   1009 ;	build/../bulkloop.c:45: EP4CFG = 0x00;
      000164 90 E6 13         [24] 1010 	mov	dptr,#_EP4CFG
      000167 E4               [12] 1011 	clr	a
      000168 F0               [24] 1012 	movx	@dptr,a
                                   1013 ;	build/../bulkloop.c:46: SYNCDELAY;
      000169 00               [12] 1014 	nop	
      00016A 00               [12] 1015 	nop	
      00016B 00               [12] 1016 	nop	
      00016C 00               [12] 1017 	nop	
                                   1018 ;	build/../bulkloop.c:47: EP8CFG = 0x00;
      00016D 90 E6 15         [24] 1019 	mov	dptr,#_EP8CFG
      000170 E4               [12] 1020 	clr	a
      000171 F0               [24] 1021 	movx	@dptr,a
                                   1022 ;	build/../bulkloop.c:48: SYNCDELAY;
      000172 00               [12] 1023 	nop	
      000173 00               [12] 1024 	nop	
      000174 00               [12] 1025 	nop	
      000175 00               [12] 1026 	nop	
                                   1027 ;	build/../bulkloop.c:50: FIFORESET = 0x80;  SYNCDELAY;  // NAK all requests from host.
      000176 90 E6 04         [24] 1028 	mov	dptr,#_FIFORESET
      000179 74 80            [12] 1029 	mov	a,#0x80
      00017B F0               [24] 1030 	movx	@dptr,a
      00017C 00               [12] 1031 	nop	
      00017D 00               [12] 1032 	nop	
      00017E 00               [12] 1033 	nop	
      00017F 00               [12] 1034 	nop	
                                   1035 ;	build/../bulkloop.c:51: FIFORESET = 0x02;  SYNCDELAY;  // Reset individual EP (2,4,6,8)
      000180 90 E6 04         [24] 1036 	mov	dptr,#_FIFORESET
      000183 74 02            [12] 1037 	mov	a,#0x02
      000185 F0               [24] 1038 	movx	@dptr,a
      000186 00               [12] 1039 	nop	
      000187 00               [12] 1040 	nop	
      000188 00               [12] 1041 	nop	
      000189 00               [12] 1042 	nop	
                                   1043 ;	build/../bulkloop.c:52: FIFORESET = 0x06;  SYNCDELAY;
      00018A 90 E6 04         [24] 1044 	mov	dptr,#_FIFORESET
      00018D 74 06            [12] 1045 	mov	a,#0x06
      00018F F0               [24] 1046 	movx	@dptr,a
      000190 00               [12] 1047 	nop	
      000191 00               [12] 1048 	nop	
      000192 00               [12] 1049 	nop	
      000193 00               [12] 1050 	nop	
                                   1051 ;	build/../bulkloop.c:53: FIFORESET = 0x00;  SYNCDELAY;  // Resume normal operation.
      000194 90 E6 04         [24] 1052 	mov	dptr,#_FIFORESET
      000197 E4               [12] 1053 	clr	a
      000198 F0               [24] 1054 	movx	@dptr,a
      000199 00               [12] 1055 	nop	
      00019A 00               [12] 1056 	nop	
      00019B 00               [12] 1057 	nop	
      00019C 00               [12] 1058 	nop	
                                   1059 ;	build/../bulkloop.c:58: EP6FIFOCFG = 0xC;  SYNCDELAY; //
      00019D 90 E6 1A         [24] 1060 	mov	dptr,#_EP6FIFOCFG
      0001A0 74 0C            [12] 1061 	mov	a,#0x0c
      0001A2 F0               [24] 1062 	movx	@dptr,a
      0001A3 00               [12] 1063 	nop	
      0001A4 00               [12] 1064 	nop	
      0001A5 00               [12] 1065 	nop	
      0001A6 00               [12] 1066 	nop	
                                   1067 ;	build/../bulkloop.c:59: EP2FIFOCFG = 0x30; SYNCDELAY; //
      0001A7 90 E6 18         [24] 1068 	mov	dptr,#_EP2FIFOCFG
      0001AA 74 30            [12] 1069 	mov	a,#0x30
      0001AC F0               [24] 1070 	movx	@dptr,a
      0001AD 00               [12] 1071 	nop	
      0001AE 00               [12] 1072 	nop	
      0001AF 00               [12] 1073 	nop	
      0001B0 00               [12] 1074 	nop	
                                   1075 ;	build/../bulkloop.c:63: PORTACFG = 0x00;  SYNCDELAY; // (delay maybe not needed)
      0001B1 90 E6 70         [24] 1076 	mov	dptr,#_PORTACFG
      0001B4 E4               [12] 1077 	clr	a
      0001B5 F0               [24] 1078 	movx	@dptr,a
      0001B6 00               [12] 1079 	nop	
      0001B7 00               [12] 1080 	nop	
      0001B8 00               [12] 1081 	nop	
      0001B9 00               [12] 1082 	nop	
                                   1083 ;	build/../bulkloop.c:66: FIFOPINPOLAR=0x00;  SYNCDELAY;
      0001BA 90 E6 09         [24] 1084 	mov	dptr,#_FIFOPINPOLAR
      0001BD E4               [12] 1085 	clr	a
      0001BE F0               [24] 1086 	movx	@dptr,a
      0001BF 00               [12] 1087 	nop	
      0001C0 00               [12] 1088 	nop	
      0001C1 00               [12] 1089 	nop	
      0001C2 00               [12] 1090 	nop	
                                   1091 ;	build/../bulkloop.c:70: EP6AUTOINLENH = 0x02; SYNCDELAY;  // MSB
      0001C3 90 E6 24         [24] 1092 	mov	dptr,#_EP6AUTOINLENH
      0001C6 74 02            [12] 1093 	mov	a,#0x02
      0001C8 F0               [24] 1094 	movx	@dptr,a
      0001C9 00               [12] 1095 	nop	
      0001CA 00               [12] 1096 	nop	
      0001CB 00               [12] 1097 	nop	
      0001CC 00               [12] 1098 	nop	
                                   1099 ;	build/../bulkloop.c:71: EP6AUTOINLENL = 0x00; SYNCDELAY;  // LSB
      0001CD 90 E6 25         [24] 1100 	mov	dptr,#_EP6AUTOINLENL
      0001D0 E4               [12] 1101 	clr	a
      0001D1 F0               [24] 1102 	movx	@dptr,a
      0001D2 00               [12] 1103 	nop	
      0001D3 00               [12] 1104 	nop	
      0001D4 00               [12] 1105 	nop	
      0001D5 00               [12] 1106 	nop	
                                   1107 ;	build/../bulkloop.c:75: }
      0001D6 22               [24] 1108 	ret
                                   1109 ;------------------------------------------------------------
                                   1110 ;Allocation info for local variables in function 'main'
                                   1111 ;------------------------------------------------------------
                                   1112 ;	build/../bulkloop.c:77: void main()
                                   1113 ;	-----------------------------------------
                                   1114 ;	 function main
                                   1115 ;	-----------------------------------------
      0001D7                       1116 _main:
                                   1117 ;	build/../bulkloop.c:79: USBCS |= 0x08;
      0001D7 90 E6 80         [24] 1118 	mov	dptr,#_USBCS
      0001DA E0               [24] 1119 	movx	a,@dptr
      0001DB 43 E0 08         [24] 1120 	orl	acc,#0x08
      0001DE F0               [24] 1121 	movx	@dptr,a
                                   1122 ;	build/../bulkloop.c:80: Initialize();
      0001DF 12 01 36         [24] 1123 	lcall	_Initialize
                                   1124 ;	build/../bulkloop.c:81: EA = 1;       // Enable All Interrupts (Глобальное разрешение прерываний 8051)
                                   1125 ;	assignBit
      0001E2 D2 AF            [12] 1126 	setb	_EA
                                   1127 ;	build/../bulkloop.c:82: USBIE = 1;    // Enable USB Interrupts
      0001E4 90 E6 5C         [24] 1128 	mov	dptr,#_USBIE
      0001E7 74 01            [12] 1129 	mov	a,#0x01
      0001E9 F0               [24] 1130 	movx	@dptr,a
                                   1131 ;	build/../bulkloop.c:85: USBCS &= ~0x08;
      0001EA 90 E6 80         [24] 1132 	mov	dptr,#_USBCS
      0001ED E0               [24] 1133 	movx	a,@dptr
      0001EE 53 E0 F7         [24] 1134 	anl	acc,#0xf7
      0001F1 F0               [24] 1135 	movx	@dptr,a
      0001F2                       1136 00104$:
                                   1137 ;	build/../bulkloop.c:88: if ( got_sud )
      0001F2 30 01 FD         [24] 1138 	jnb	_got_sud,00104$
                                   1139 ;	build/../bulkloop.c:90: handle_setupdata(); // Отвечаем хосту, отдаем PID 1004 из dscr.a51
      0001F5 12 04 59         [24] 1140 	lcall	_handle_setupdata
                                   1141 ;	build/../bulkloop.c:91: got_sud = FALSE;    // Сбрасываем флаг для следующего запроса
                                   1142 ;	assignBit
      0001F8 C2 01            [12] 1143 	clr	_got_sud
                                   1144 ;	build/../bulkloop.c:95: }
      0001FA 80 F6            [24] 1145 	sjmp	00104$
                                   1146 ;------------------------------------------------------------
                                   1147 ;Allocation info for local variables in function 'handle_get_descriptor'
                                   1148 ;------------------------------------------------------------
                                   1149 ;	build/../bulkloop.c:105: BOOL handle_get_descriptor(void) {
                                   1150 ;	-----------------------------------------
                                   1151 ;	 function handle_get_descriptor
                                   1152 ;	-----------------------------------------
      0001FC                       1153 _handle_get_descriptor:
                                   1154 ;	build/../bulkloop.c:106: return FALSE;
      0001FC 75 82 00         [24] 1155 	mov	dpl, #0x00
                                   1156 ;	build/../bulkloop.c:107: }
      0001FF 22               [24] 1157 	ret
                                   1158 ;------------------------------------------------------------
                                   1159 ;Allocation info for local variables in function 'handle_vendorcommand'
                                   1160 ;------------------------------------------------------------
                                   1161 ;cmd           Allocated to registers r7 
                                   1162 ;pep           Allocated to registers r5 r6 
                                   1163 ;------------------------------------------------------------
                                   1164 ;	build/../bulkloop.c:112: BOOL handle_vendorcommand(BYTE cmd) {
                                   1165 ;	-----------------------------------------
                                   1166 ;	 function handle_vendorcommand
                                   1167 ;	-----------------------------------------
      000200                       1168 _handle_vendorcommand:
      000200 AF 82            [24] 1169 	mov	r7, dpl
                                   1170 ;	build/../bulkloop.c:114: switch ( cmd ) {
      000202 BF B1 51         [24] 1171 	cjne	r7,#0xb1,00104$
                                   1172 ;	build/../bulkloop.c:118: __xdata BYTE* pep= ep_addr(SETUPDAT[2]);
      000205 90 E6 BA         [24] 1173 	mov	dptr,#(_SETUPDAT + 0x0002)
      000208 E0               [24] 1174 	movx	a,@dptr
      000209 F5 82            [12] 1175 	mov	dpl,a
      00020B C0 07            [24] 1176 	push	ar7
      00020D 12 05 77         [24] 1177 	lcall	_ep_addr
                                   1178 ;	build/../bulkloop.c:119: printf ( "ep %02x\n" , *pep );
      000210 AD 82            [24] 1179 	mov	r5,dpl
      000212 AE 83            [24] 1180 	mov  r6,dph
      000214 E0               [24] 1181 	movx	a,@dptr
      000215 FC               [12] 1182 	mov	r4,a
      000216 7B 00            [12] 1183 	mov	r3,#0x00
      000218 C0 06            [24] 1184 	push	ar6
      00021A C0 05            [24] 1185 	push	ar5
      00021C C0 04            [24] 1186 	push	ar4
      00021E C0 03            [24] 1187 	push	ar3
      000220 74 FB            [12] 1188 	mov	a,#___str_0
      000222 C0 E0            [24] 1189 	push	acc
      000224 74 11            [12] 1190 	mov	a,#(___str_0 >> 8)
      000226 C0 E0            [24] 1191 	push	acc
      000228 74 80            [12] 1192 	mov	a,#0x80
      00022A C0 E0            [24] 1193 	push	acc
      00022C 12 08 A2         [24] 1194 	lcall	_printf
      00022F E5 81            [12] 1195 	mov	a,sp
      000231 24 FB            [12] 1196 	add	a,#0xfb
      000233 F5 81            [12] 1197 	mov	sp,a
      000235 D0 05            [24] 1198 	pop	ar5
      000237 D0 06            [24] 1199 	pop	ar6
      000239 D0 07            [24] 1200 	pop	ar7
                                   1201 ;	build/../bulkloop.c:120: if (pep) {
      00023B ED               [12] 1202 	mov	a,r5
      00023C 4E               [12] 1203 	orl	a,r6
      00023D 60 17            [24] 1204 	jz	00104$
                                   1205 ;	build/../bulkloop.c:121: EP0BUF[0] = *pep;
      00023F 8D 82            [24] 1206 	mov	dpl,r5
      000241 8E 83            [24] 1207 	mov	dph,r6
      000243 E0               [24] 1208 	movx	a,@dptr
      000244 90 E7 40         [24] 1209 	mov	dptr,#_EP0BUF
      000247 F0               [24] 1210 	movx	@dptr,a
                                   1211 ;	build/../bulkloop.c:122: EP0BCH=0;
      000248 90 E6 8A         [24] 1212 	mov	dptr,#_EP0BCH
      00024B E4               [12] 1213 	clr	a
      00024C F0               [24] 1214 	movx	@dptr,a
                                   1215 ;	build/../bulkloop.c:123: EP0BCL=1;
      00024D 90 E6 8B         [24] 1216 	mov	dptr,#_EP0BCL
      000250 04               [12] 1217 	inc	a
      000251 F0               [24] 1218 	movx	@dptr,a
                                   1219 ;	build/../bulkloop.c:124: return TRUE;
      000252 75 82 01         [24] 1220 	mov	dpl, #0x01
                                   1221 ;	build/../bulkloop.c:127: default:
      000255 22               [24] 1222 	ret
      000256                       1223 00104$:
                                   1224 ;	build/../bulkloop.c:128: printf ( "Need to implement vendor command: %02x\n", cmd );
      000256 7E 00            [12] 1225 	mov	r6,#0x00
      000258 C0 07            [24] 1226 	push	ar7
      00025A C0 06            [24] 1227 	push	ar6
      00025C 74 04            [12] 1228 	mov	a,#___str_1
      00025E C0 E0            [24] 1229 	push	acc
      000260 74 12            [12] 1230 	mov	a,#(___str_1 >> 8)
      000262 C0 E0            [24] 1231 	push	acc
      000264 74 80            [12] 1232 	mov	a,#0x80
      000266 C0 E0            [24] 1233 	push	acc
      000268 12 08 A2         [24] 1234 	lcall	_printf
      00026B E5 81            [12] 1235 	mov	a,sp
      00026D 24 FB            [12] 1236 	add	a,#0xfb
      00026F F5 81            [12] 1237 	mov	sp,a
                                   1238 ;	build/../bulkloop.c:130: return FALSE;
      000271 75 82 00         [24] 1239 	mov	dpl, #0x00
                                   1240 ;	build/../bulkloop.c:131: }
      000274 22               [24] 1241 	ret
                                   1242 ;------------------------------------------------------------
                                   1243 ;Allocation info for local variables in function 'handle_get_interface'
                                   1244 ;------------------------------------------------------------
                                   1245 ;alt_ifc       Allocated with name '_handle_get_interface_PARM_2'
                                   1246 ;ifc           Allocated to registers r7 
                                   1247 ;------------------------------------------------------------
                                   1248 ;	build/../bulkloop.c:134: BOOL handle_get_interface(BYTE ifc, BYTE* alt_ifc) {
                                   1249 ;	-----------------------------------------
                                   1250 ;	 function handle_get_interface
                                   1251 ;	-----------------------------------------
      000275                       1252 _handle_get_interface:
      000275 AF 82            [24] 1253 	mov	r7, dpl
                                   1254 ;	build/../bulkloop.c:135: printf ( "Get Interface\n" );
      000277 C0 07            [24] 1255 	push	ar7
      000279 74 2C            [12] 1256 	mov	a,#___str_2
      00027B C0 E0            [24] 1257 	push	acc
      00027D 74 12            [12] 1258 	mov	a,#(___str_2 >> 8)
      00027F C0 E0            [24] 1259 	push	acc
      000281 74 80            [12] 1260 	mov	a,#0x80
      000283 C0 E0            [24] 1261 	push	acc
      000285 12 08 A2         [24] 1262 	lcall	_printf
      000288 15 81            [12] 1263 	dec	sp
      00028A 15 81            [12] 1264 	dec	sp
      00028C 15 81            [12] 1265 	dec	sp
      00028E D0 07            [24] 1266 	pop	ar7
                                   1267 ;	build/../bulkloop.c:136: if (ifc==0) {*alt_ifc=0; return TRUE;} else { return FALSE;}
      000290 EF               [12] 1268 	mov	a,r7
      000291 70 14            [24] 1269 	jnz	00102$
      000293 AD 17            [24] 1270 	mov	r5,_handle_get_interface_PARM_2
      000295 AE 18            [24] 1271 	mov	r6,(_handle_get_interface_PARM_2 + 1)
      000297 AF 19            [24] 1272 	mov	r7,(_handle_get_interface_PARM_2 + 2)
      000299 8D 82            [24] 1273 	mov	dpl,r5
      00029B 8E 83            [24] 1274 	mov	dph,r6
      00029D 8F F0            [24] 1275 	mov	b,r7
      00029F E4               [12] 1276 	clr	a
      0002A0 12 08 47         [24] 1277 	lcall	__gptrput
      0002A3 75 82 01         [24] 1278 	mov	dpl, #0x01
      0002A6 22               [24] 1279 	ret
      0002A7                       1280 00102$:
      0002A7 75 82 00         [24] 1281 	mov	dpl, #0x00
                                   1282 ;	build/../bulkloop.c:137: }
      0002AA 22               [24] 1283 	ret
                                   1284 ;------------------------------------------------------------
                                   1285 ;Allocation info for local variables in function 'handle_set_interface'
                                   1286 ;------------------------------------------------------------
                                   1287 ;alt_ifc       Allocated with name '_handle_set_interface_PARM_2'
                                   1288 ;ifc           Allocated to registers r7 
                                   1289 ;x             Allocated to registers 
                                   1290 ;x             Allocated to registers 
                                   1291 ;------------------------------------------------------------
                                   1292 ;	build/../bulkloop.c:138: BOOL handle_set_interface(BYTE ifc, BYTE alt_ifc) {
                                   1293 ;	-----------------------------------------
                                   1294 ;	 function handle_set_interface
                                   1295 ;	-----------------------------------------
      0002AB                       1296 _handle_set_interface:
      0002AB AF 82            [24] 1297 	mov	r7, dpl
                                   1298 ;	build/../bulkloop.c:139: printf ( "Set interface %d to alt: %d\n" , ifc, alt_ifc );
      0002AD AD 1A            [24] 1299 	mov	r5,_handle_set_interface_PARM_2
      0002AF 7E 00            [12] 1300 	mov	r6,#0x00
      0002B1 8F 03            [24] 1301 	mov	ar3,r7
      0002B3 7C 00            [12] 1302 	mov	r4,#0x00
      0002B5 C0 07            [24] 1303 	push	ar7
      0002B7 C0 05            [24] 1304 	push	ar5
      0002B9 C0 06            [24] 1305 	push	ar6
      0002BB C0 03            [24] 1306 	push	ar3
      0002BD C0 04            [24] 1307 	push	ar4
      0002BF 74 3B            [12] 1308 	mov	a,#___str_3
      0002C1 C0 E0            [24] 1309 	push	acc
      0002C3 74 12            [12] 1310 	mov	a,#(___str_3 >> 8)
      0002C5 C0 E0            [24] 1311 	push	acc
      0002C7 74 80            [12] 1312 	mov	a,#0x80
      0002C9 C0 E0            [24] 1313 	push	acc
      0002CB 12 08 A2         [24] 1314 	lcall	_printf
      0002CE E5 81            [12] 1315 	mov	a,sp
      0002D0 24 F9            [12] 1316 	add	a,#0xf9
      0002D2 F5 81            [12] 1317 	mov	sp,a
      0002D4 D0 07            [24] 1318 	pop	ar7
                                   1319 ;	build/../bulkloop.c:141: if (ifc==0&&alt_ifc==0) {
      0002D6 EF               [12] 1320 	mov	a,r7
      0002D7 70 69            [24] 1321 	jnz	00112$
      0002D9 E5 1A            [12] 1322 	mov	a,_handle_set_interface_PARM_2
      0002DB 70 65            [24] 1323 	jnz	00112$
                                   1324 ;	build/../bulkloop.c:144: RESETTOGGLE(0x02);
      0002DD 90 E6 83         [24] 1325 	mov	dptr,#_TOGCTL
      0002E0 74 02            [12] 1326 	mov	a,#0x02
      0002E2 F0               [24] 1327 	movx	@dptr,a
      0002E3 74 22            [12] 1328 	mov	a,#0x22
      0002E5 F0               [24] 1329 	movx	@dptr,a
                                   1330 ;	build/../bulkloop.c:145: RESETTOGGLE(0x86);
      0002E6 74 16            [12] 1331 	mov	a,#0x16
      0002E8 F0               [24] 1332 	movx	@dptr,a
      0002E9 74 36            [12] 1333 	mov	a,#0x36
      0002EB F0               [24] 1334 	movx	@dptr,a
                                   1335 ;	build/../bulkloop.c:147: RESETFIFO(0x02);
      0002EC 90 E6 04         [24] 1336 	mov	dptr,#_FIFORESET
      0002EF 74 80            [12] 1337 	mov	a,#0x80
      0002F1 F0               [24] 1338 	movx	@dptr,a
      0002F2 00               [12] 1339 	nop	
      0002F3 00               [12] 1340 	nop	
      0002F4 00               [12] 1341 	nop	
      0002F5 00               [12] 1342 	nop	
      0002F6 90 E6 04         [24] 1343 	mov	dptr,#_FIFORESET
      0002F9 74 82            [12] 1344 	mov	a,#0x82
      0002FB F0               [24] 1345 	movx	@dptr,a
      0002FC 00               [12] 1346 	nop	
      0002FD 00               [12] 1347 	nop	
      0002FE 00               [12] 1348 	nop	
      0002FF 00               [12] 1349 	nop	
      000300 90 E6 04         [24] 1350 	mov	dptr,#_FIFORESET
      000303 E4               [12] 1351 	clr	a
      000304 F0               [24] 1352 	movx	@dptr,a
      000305 00               [12] 1353 	nop	
      000306 00               [12] 1354 	nop	
      000307 00               [12] 1355 	nop	
      000308 00               [12] 1356 	nop	
                                   1357 ;	build/../bulkloop.c:148: EP2BCL=0x80;
      000309 90 E6 91         [24] 1358 	mov	dptr,#_EP2BCL
      00030C 74 80            [12] 1359 	mov	a,#0x80
      00030E F0               [24] 1360 	movx	@dptr,a
                                   1361 ;	build/../bulkloop.c:149: SYNCDELAY;
      00030F 00               [12] 1362 	nop	
      000310 00               [12] 1363 	nop	
      000311 00               [12] 1364 	nop	
      000312 00               [12] 1365 	nop	
                                   1366 ;	build/../bulkloop.c:150: EP2BCL=0X80;
      000313 90 E6 91         [24] 1367 	mov	dptr,#_EP2BCL
      000316 74 80            [12] 1368 	mov	a,#0x80
      000318 F0               [24] 1369 	movx	@dptr,a
                                   1370 ;	build/../bulkloop.c:151: SYNCDELAY;
      000319 00               [12] 1371 	nop	
      00031A 00               [12] 1372 	nop	
      00031B 00               [12] 1373 	nop	
      00031C 00               [12] 1374 	nop	
                                   1375 ;	build/../bulkloop.c:152: RESETFIFO(0x06);
      00031D 90 E6 04         [24] 1376 	mov	dptr,#_FIFORESET
      000320 74 80            [12] 1377 	mov	a,#0x80
      000322 F0               [24] 1378 	movx	@dptr,a
      000323 00               [12] 1379 	nop	
      000324 00               [12] 1380 	nop	
      000325 00               [12] 1381 	nop	
      000326 00               [12] 1382 	nop	
      000327 90 E6 04         [24] 1383 	mov	dptr,#_FIFORESET
      00032A 74 86            [12] 1384 	mov	a,#0x86
      00032C F0               [24] 1385 	movx	@dptr,a
      00032D 00               [12] 1386 	nop	
      00032E 00               [12] 1387 	nop	
      00032F 00               [12] 1388 	nop	
      000330 00               [12] 1389 	nop	
      000331 90 E6 04         [24] 1390 	mov	dptr,#_FIFORESET
      000334 E4               [12] 1391 	clr	a
      000335 F0               [24] 1392 	movx	@dptr,a
      000336 00               [12] 1393 	nop	
      000337 00               [12] 1394 	nop	
      000338 00               [12] 1395 	nop	
      000339 00               [12] 1396 	nop	
                                   1397 ;	build/../bulkloop.c:153: SYNCDELAY;
      00033A 00               [12] 1398 	nop	
      00033B 00               [12] 1399 	nop	
      00033C 00               [12] 1400 	nop	
      00033D 00               [12] 1401 	nop	
                                   1402 ;	build/../bulkloop.c:155: return TRUE;
      00033E 75 82 01         [24] 1403 	mov	dpl, #0x01
      000341 22               [24] 1404 	ret
      000342                       1405 00112$:
                                   1406 ;	build/../bulkloop.c:157: return FALSE;
      000342 75 82 00         [24] 1407 	mov	dpl, #0x00
                                   1408 ;	build/../bulkloop.c:158: }
      000345 22               [24] 1409 	ret
                                   1410 ;------------------------------------------------------------
                                   1411 ;Allocation info for local variables in function 'handle_get_configuration'
                                   1412 ;------------------------------------------------------------
                                   1413 ;	build/../bulkloop.c:161: BYTE handle_get_configuration(void) {
                                   1414 ;	-----------------------------------------
                                   1415 ;	 function handle_get_configuration
                                   1416 ;	-----------------------------------------
      000346                       1417 _handle_get_configuration:
                                   1418 ;	build/../bulkloop.c:162: return 1;
      000346 75 82 01         [24] 1419 	mov	dpl, #0x01
                                   1420 ;	build/../bulkloop.c:163: }
      000349 22               [24] 1421 	ret
                                   1422 ;------------------------------------------------------------
                                   1423 ;Allocation info for local variables in function 'handle_set_configuration'
                                   1424 ;------------------------------------------------------------
                                   1425 ;cfg           Allocated to registers r7 
                                   1426 ;------------------------------------------------------------
                                   1427 ;	build/../bulkloop.c:164: BOOL handle_set_configuration(BYTE cfg) {
                                   1428 ;	-----------------------------------------
                                   1429 ;	 function handle_set_configuration
                                   1430 ;	-----------------------------------------
      00034A                       1431 _handle_set_configuration:
      00034A AF 82            [24] 1432 	mov	r7, dpl
                                   1433 ;	build/../bulkloop.c:165: return cfg==1 ? TRUE : FALSE; // we only handle cfg 1
      00034C BF 01 04         [24] 1434 	cjne	r7,#0x01,00103$
      00034F 7F 01            [12] 1435 	mov	r7,#0x01
      000351 80 02            [24] 1436 	sjmp	00104$
      000353                       1437 00103$:
      000353 7F 00            [12] 1438 	mov	r7,#0x00
      000355                       1439 00104$:
      000355 8F 82            [24] 1440 	mov	dpl,r7
                                   1441 ;	build/../bulkloop.c:166: }
      000357 22               [24] 1442 	ret
                                   1443 ;------------------------------------------------------------
                                   1444 ;Allocation info for local variables in function 'sudav_isr'
                                   1445 ;------------------------------------------------------------
                                   1446 ;	build/../bulkloop.c:170: void sudav_isr(void) __interrupt (SUDAV_ISR) {
                                   1447 ;	-----------------------------------------
                                   1448 ;	 function sudav_isr
                                   1449 ;	-----------------------------------------
      000358                       1450 _sudav_isr:
      000358 C0 E0            [24] 1451 	push	acc
      00035A C0 82            [24] 1452 	push	dpl
      00035C C0 83            [24] 1453 	push	dph
                                   1454 ;	build/../bulkloop.c:172: got_sud=TRUE;
                                   1455 ;	assignBit
      00035E D2 01            [12] 1456 	setb	_got_sud
                                   1457 ;	build/../bulkloop.c:173: CLEAR_SUDAV();
      000360 53 91 EF         [24] 1458 	anl	_EXIF,#0xef
      000363 90 E6 5D         [24] 1459 	mov	dptr,#_USBIRQ
      000366 74 01            [12] 1460 	mov	a,#0x01
      000368 F0               [24] 1461 	movx	@dptr,a
                                   1462 ;	build/../bulkloop.c:174: }
      000369 D0 83            [24] 1463 	pop	dph
      00036B D0 82            [24] 1464 	pop	dpl
      00036D D0 E0            [24] 1465 	pop	acc
      00036F 32               [24] 1466 	reti
                                   1467 ;	eliminated unneeded mov psw,# (no regs used in bank)
                                   1468 ;	eliminated unneeded push/pop not_psw
                                   1469 ;	eliminated unneeded push/pop b
                                   1470 ;------------------------------------------------------------
                                   1471 ;Allocation info for local variables in function 'sof_isr'
                                   1472 ;------------------------------------------------------------
                                   1473 ;	build/../bulkloop.c:178: void sof_isr (void) __interrupt (SOF_ISR) __using (1) {
                                   1474 ;	-----------------------------------------
                                   1475 ;	 function sof_isr
                                   1476 ;	-----------------------------------------
      000370                       1477 _sof_isr:
                           00000F  1478 	ar7 = 0x0f
                           00000E  1479 	ar6 = 0x0e
                           00000D  1480 	ar5 = 0x0d
                           00000C  1481 	ar4 = 0x0c
                           00000B  1482 	ar3 = 0x0b
                           00000A  1483 	ar2 = 0x0a
                           000009  1484 	ar1 = 0x09
                           000008  1485 	ar0 = 0x08
      000370 C0 E0            [24] 1486 	push	acc
      000372 C0 82            [24] 1487 	push	dpl
      000374 C0 83            [24] 1488 	push	dph
      000376 C0 D0            [24] 1489 	push	psw
      000378 75 D0 08         [24] 1490 	mov	psw,#0x08
                                   1491 ;	build/../bulkloop.c:179: ++sofct;
      00037B 90 3C 00         [24] 1492 	mov	dptr,#_sofct
      00037E E0               [24] 1493 	movx	a,@dptr
      00037F 24 01            [12] 1494 	add	a, #0x01
      000381 F0               [24] 1495 	movx	@dptr,a
      000382 A3               [24] 1496 	inc	dptr
      000383 E0               [24] 1497 	movx	a,@dptr
      000384 34 00            [12] 1498 	addc	a, #0x00
      000386 F0               [24] 1499 	movx	@dptr,a
                                   1500 ;	build/../bulkloop.c:180: if(sofct==8000) { // about 8000 sof interrupts per second at high speed
      000387 90 3C 00         [24] 1501 	mov	dptr,#_sofct
      00038A E0               [24] 1502 	movx	a,@dptr
      00038B FE               [12] 1503 	mov	r6,a
      00038C A3               [24] 1504 	inc	dptr
      00038D E0               [24] 1505 	movx	a,@dptr
      00038E FF               [12] 1506 	mov	r7,a
      00038F BE 40 19         [24] 1507 	cjne	r6,#0x40,00105$
      000392 BF 1F 16         [24] 1508 	cjne	r7,#0x1f,00105$
                                   1509 ;	build/../bulkloop.c:181: on5=!on5;
      000395 B2 03            [12] 1510 	cpl	_on5
                                   1511 ;	build/../bulkloop.c:182: if (on5) {d5on();} else {d5off();}
      000397 30 03 06         [24] 1512 	jnb	_on5,00102$
      00039A 75 92 B8         [24] 1513 	mov __XPAGE, #0xB8 
      00039D E2               [24] 1514 	movx a, @r0 
      00039E 80 04            [24] 1515 	sjmp	00103$
      0003A0                       1516 00102$:
      0003A0 75 92 B0         [24] 1517 	mov __XPAGE, #0xB0 
      0003A3 E2               [24] 1518 	movx a, @r0 
      0003A4                       1519 00103$:
                                   1520 ;	build/../bulkloop.c:183: sofct=0;
      0003A4 90 3C 00         [24] 1521 	mov	dptr,#_sofct
      0003A7 E4               [12] 1522 	clr	a
      0003A8 F0               [24] 1523 	movx	@dptr,a
      0003A9 A3               [24] 1524 	inc	dptr
      0003AA F0               [24] 1525 	movx	@dptr,a
      0003AB                       1526 00105$:
                                   1527 ;	build/../bulkloop.c:185: CLEAR_SOF();
      0003AB 53 91 EF         [24] 1528 	anl	_EXIF,#0xef
      0003AE 90 E6 5D         [24] 1529 	mov	dptr,#_USBIRQ
      0003B1 74 02            [12] 1530 	mov	a,#0x02
      0003B3 F0               [24] 1531 	movx	@dptr,a
                                   1532 ;	build/../bulkloop.c:186: }
      0003B4 D0 D0            [24] 1533 	pop	psw
      0003B6 D0 83            [24] 1534 	pop	dph
      0003B8 D0 82            [24] 1535 	pop	dpl
      0003BA D0 E0            [24] 1536 	pop	acc
      0003BC 02 00 9E         [24] 1537 	ljmp	sdcc_atomic_maybe_rollback
                                   1538 ;	eliminated unneeded push/pop b
                                   1539 ;------------------------------------------------------------
                                   1540 ;Allocation info for local variables in function 'usbreset_isr'
                                   1541 ;------------------------------------------------------------
                                   1542 ;	build/../bulkloop.c:188: void usbreset_isr(void) __interrupt (USBRESET_ISR) {
                                   1543 ;	-----------------------------------------
                                   1544 ;	 function usbreset_isr
                                   1545 ;	-----------------------------------------
      0003BF                       1546 _usbreset_isr:
                           000007  1547 	ar7 = 0x07
                           000006  1548 	ar6 = 0x06
                           000005  1549 	ar5 = 0x05
                           000004  1550 	ar4 = 0x04
                           000003  1551 	ar3 = 0x03
                           000002  1552 	ar2 = 0x02
                           000001  1553 	ar1 = 0x01
                           000000  1554 	ar0 = 0x00
      0003BF C0 21            [24] 1555 	push	bits
      0003C1 C0 E0            [24] 1556 	push	acc
      0003C3 C0 F0            [24] 1557 	push	b
      0003C5 C0 82            [24] 1558 	push	dpl
      0003C7 C0 83            [24] 1559 	push	dph
      0003C9 C0 07            [24] 1560 	push	(0+7)
      0003CB C0 06            [24] 1561 	push	(0+6)
      0003CD C0 05            [24] 1562 	push	(0+5)
      0003CF C0 04            [24] 1563 	push	(0+4)
      0003D1 C0 03            [24] 1564 	push	(0+3)
      0003D3 C0 02            [24] 1565 	push	(0+2)
      0003D5 C0 01            [24] 1566 	push	(0+1)
      0003D7 C0 00            [24] 1567 	push	(0+0)
      0003D9 C0 D0            [24] 1568 	push	psw
      0003DB 75 D0 00         [24] 1569 	mov	psw,#0x00
                                   1570 ;	build/../bulkloop.c:189: handle_hispeed(FALSE);
      0003DE 75 82 00         [24] 1571 	mov	dpl, #0x00
      0003E1 12 07 4B         [24] 1572 	lcall	_handle_hispeed
                                   1573 ;	build/../bulkloop.c:190: CLEAR_USBRESET();
      0003E4 53 91 EF         [24] 1574 	anl	_EXIF,#0xef
      0003E7 90 E6 5D         [24] 1575 	mov	dptr,#_USBIRQ
      0003EA 74 10            [12] 1576 	mov	a,#0x10
      0003EC F0               [24] 1577 	movx	@dptr,a
                                   1578 ;	build/../bulkloop.c:191: }
      0003ED D0 D0            [24] 1579 	pop	psw
      0003EF D0 00            [24] 1580 	pop	(0+0)
      0003F1 D0 01            [24] 1581 	pop	(0+1)
      0003F3 D0 02            [24] 1582 	pop	(0+2)
      0003F5 D0 03            [24] 1583 	pop	(0+3)
      0003F7 D0 04            [24] 1584 	pop	(0+4)
      0003F9 D0 05            [24] 1585 	pop	(0+5)
      0003FB D0 06            [24] 1586 	pop	(0+6)
      0003FD D0 07            [24] 1587 	pop	(0+7)
      0003FF D0 83            [24] 1588 	pop	dph
      000401 D0 82            [24] 1589 	pop	dpl
      000403 D0 F0            [24] 1590 	pop	b
      000405 D0 E0            [24] 1591 	pop	acc
      000407 D0 21            [24] 1592 	pop	bits
      000409 02 00 9E         [24] 1593 	ljmp	sdcc_atomic_maybe_rollback
                                   1594 ;------------------------------------------------------------
                                   1595 ;Allocation info for local variables in function 'hispeed_isr'
                                   1596 ;------------------------------------------------------------
                                   1597 ;	build/../bulkloop.c:192: void hispeed_isr(void) __interrupt (HISPEED_ISR) {
                                   1598 ;	-----------------------------------------
                                   1599 ;	 function hispeed_isr
                                   1600 ;	-----------------------------------------
      00040C                       1601 _hispeed_isr:
      00040C C0 21            [24] 1602 	push	bits
      00040E C0 E0            [24] 1603 	push	acc
      000410 C0 F0            [24] 1604 	push	b
      000412 C0 82            [24] 1605 	push	dpl
      000414 C0 83            [24] 1606 	push	dph
      000416 C0 07            [24] 1607 	push	(0+7)
      000418 C0 06            [24] 1608 	push	(0+6)
      00041A C0 05            [24] 1609 	push	(0+5)
      00041C C0 04            [24] 1610 	push	(0+4)
      00041E C0 03            [24] 1611 	push	(0+3)
      000420 C0 02            [24] 1612 	push	(0+2)
      000422 C0 01            [24] 1613 	push	(0+1)
      000424 C0 00            [24] 1614 	push	(0+0)
      000426 C0 D0            [24] 1615 	push	psw
      000428 75 D0 00         [24] 1616 	mov	psw,#0x00
                                   1617 ;	build/../bulkloop.c:193: handle_hispeed(TRUE);
      00042B 75 82 01         [24] 1618 	mov	dpl, #0x01
      00042E 12 07 4B         [24] 1619 	lcall	_handle_hispeed
                                   1620 ;	build/../bulkloop.c:194: CLEAR_HISPEED();
      000431 53 91 EF         [24] 1621 	anl	_EXIF,#0xef
      000434 90 E6 5D         [24] 1622 	mov	dptr,#_USBIRQ
      000437 74 20            [12] 1623 	mov	a,#0x20
      000439 F0               [24] 1624 	movx	@dptr,a
                                   1625 ;	build/../bulkloop.c:195: }
      00043A D0 D0            [24] 1626 	pop	psw
      00043C D0 00            [24] 1627 	pop	(0+0)
      00043E D0 01            [24] 1628 	pop	(0+1)
      000440 D0 02            [24] 1629 	pop	(0+2)
      000442 D0 03            [24] 1630 	pop	(0+3)
      000444 D0 04            [24] 1631 	pop	(0+4)
      000446 D0 05            [24] 1632 	pop	(0+5)
      000448 D0 06            [24] 1633 	pop	(0+6)
      00044A D0 07            [24] 1634 	pop	(0+7)
      00044C D0 83            [24] 1635 	pop	dph
      00044E D0 82            [24] 1636 	pop	dpl
      000450 D0 F0            [24] 1637 	pop	b
      000452 D0 E0            [24] 1638 	pop	acc
      000454 D0 21            [24] 1639 	pop	bits
      000456 02 00 9E         [24] 1640 	ljmp	sdcc_atomic_maybe_rollback
                                   1641 	.area CSEG    (CODE)
                                   1642 	.area CONST   (CODE)
                                   1643 	.area CONST   (CODE)
      0011FB                       1644 ___str_0:
      0011FB 65 70 20 25 30 32 78  1645 	.ascii "ep %02x"
      001202 0A                    1646 	.db 0x0a
      001203 00                    1647 	.db 0x00
                                   1648 	.area CSEG    (CODE)
                                   1649 	.area CONST   (CODE)
      001204                       1650 ___str_1:
      001204 4E 65 65 64 20 74 6F  1651 	.ascii "Need to implement vendor command: %02x"
             20 69 6D 70 6C 65 6D
             65 6E 74 20 76 65 6E
             64 6F 72 20 63 6F 6D
             6D 61 6E 64 3A 20 25
             30 32 78
      00122A 0A                    1652 	.db 0x0a
      00122B 00                    1653 	.db 0x00
                                   1654 	.area CSEG    (CODE)
                                   1655 	.area CONST   (CODE)
      00122C                       1656 ___str_2:
      00122C 47 65 74 20 49 6E 74  1657 	.ascii "Get Interface"
             65 72 66 61 63 65
      001239 0A                    1658 	.db 0x0a
      00123A 00                    1659 	.db 0x00
                                   1660 	.area CSEG    (CODE)
                                   1661 	.area CONST   (CODE)
      00123B                       1662 ___str_3:
      00123B 53 65 74 20 69 6E 74  1663 	.ascii "Set interface %d to alt: %d"
             65 72 66 61 63 65 20
             25 64 20 74 6F 20 61
             6C 74 3A 20 25 64
      001256 0A                    1664 	.db 0x0a
      001257 00                    1665 	.db 0x00
                                   1666 	.area CSEG    (CODE)
                                   1667 	.area XINIT   (CODE)
      001263                       1668 __xinit__sofct:
      001263 00 00                 1669 	.byte #0x00, #0x00	; 0
                                   1670 	.area CABS    (ABS,CODE)

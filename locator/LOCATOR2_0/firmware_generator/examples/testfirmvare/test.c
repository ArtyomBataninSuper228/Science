/**
 * Copyright (C) 2009 Ubixum, Inc.
 *
 * This library is free software; you can redistribute it and/or
 * modify it under the terms of the GNU Lesser General Public
 * License as published by the Free Software Foundation; either
 * version 2.1 of the License, or (at your option) any later version.
 *
 * This library is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
 * Lesser General Public License for more details.
 *
 * You should have received a copy of the GNU Lesser General Public
 * License along with this library; if not, write to the Free Software
 * Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA  02110-1301  USA
 **/
#include <stdio.h>

#include <fx2regs.h>
#include <fx2macros.h>
#include <serial.h>
#include <delay.h>
#include <autovector.h>
#include <lights.h>
#include <setupdat.h>
#include <eputils.h>


#define SYNCDELAY SYNCDELAY4
#define REARMVAL 0x80
#define REARM() EP2BCL=REARMVAL



volatile WORD bytes;
volatile __bit gotbuf;
volatile BYTE icount;
volatile __bit got_sud;
DWORD lcount;
__bit on;


static void Initialize(void){
    REVCTL=0x03; // not using advanced endpoint controls

    d2off();
    on=0;
    lcount=0;
    got_sud=FALSE;
    icount=0;
    gotbuf=FALSE;
    bytes=0;



    // renumerate
    RENUMERATE_UNCOND();


    SETCPUFREQ(CLK_48M);
    SETIF48MHZ();
    sio0_init(57600);


    USE_USB_INTS();
    ENABLE_SUDAV();
    ENABLE_SOF();
    ENABLE_HISPEED();
    ENABLE_USBRESET();


    // only valid endpoints are 2/6
    IFCONFIG = 0xE3; //11100011 #int_clock, 48mhz, clk_out, invert, sync, byte2????, slavefifo(1 1)
    EP2CFG = 0xA2; // 10100010 #valid, out (to fx2lp), 10 - bulk, 512byte buffer, always 0, double buffer
    SYNCDELAY;
    EP6CFG = 0xE2; // 11100010 -||- from fx2lp to host
    SYNCDELAY;
    EP1INCFG &= ~bmVALID;
    SYNCDELAY;
    EP1OUTCFG &= ~bmVALID;
    SYNCDELAY;
    EP4CFG &= ~bmVALID;
    SYNCDELAY;
    EP8CFG &= ~bmVALID;
    SYNCDELAY;

    FIFORESET = 0x80;  SYNCDELAY;  // NAK all requests from host.
    FIFORESET = 0x02;  SYNCDELAY;  // Reset individual EP (2,4,6,8)
    FIFORESET = 0x06;  SYNCDELAY;
    FIFORESET = 0x00;  SYNCDELAY;  // Resume normal operation.

    // Configure EP6 for AUTOIN, 8bit wide bus, EP2 for AUTOOUT 8 bit wide.
    EP6FIFOCFG = 0xC;  SYNCDELAY; //
    EP2FIFOCFG = 0x30; SYNCDELAY; //

    EP6AUTOINLENH = 0x02; SYNCDELAY;  // MSB
    EP6AUTOINLENL = 0x00; SYNCDELAY;  // LSB

    PORTACFG &= ~0x40; // Отключаем функцию SLCS на ножке PA7
    SYNCDELAY;
    FIFOPINPOLAR=0x00;  SYNCDELAY;



 // arm ep2
 EP2BCL = 0x80; // write once
 SYNCDELAY;
 EP2BCL = 0x80; // do it again


 // make it so we enumberate


    EA=1; // global interrupt enable
 printf ( "Done initializing stuff\n" );


 d3off();
}

void main()
{
    Initialize();

    for(;;) {
    if ( got_sud ) {
      printf ( "Handle setupdata\n" );
      handle_setupdata();
      got_sud=FALSE;
  }
    }
}


// copied routines from setupdat.h

BOOL handle_get_descriptor(void) {
  return FALSE;
}

// value (low byte) = ep
#define VC_EPSTAT 0xB1

BOOL handle_vendorcommand(BYTE cmd) {

 switch ( cmd ) {

     case VC_EPSTAT:
        {
         __xdata BYTE* pep= ep_addr(SETUPDAT[2]);
         printf ( "ep %02x\n" , *pep );
         if (pep) {
          EP0BUF[0] = *pep;
          EP0BCH=0;
          EP0BCL=1;
          return TRUE;
         }
        }
     default:
          printf ( "Need to implement vendor command: %02x\n", cmd );
 }
 return FALSE;
}

// this firmware only supports 0,0
BOOL handle_get_interface(BYTE ifc, BYTE* alt_ifc) {
 printf ( "Get Interface\n" );
 if (ifc==0) {*alt_ifc=0; return TRUE;} else { return FALSE;}
}
BOOL handle_set_interface(BYTE ifc, BYTE alt_ifc) {
 printf ( "Set interface %d to alt: %d\n" , ifc, alt_ifc );

 if (ifc==0&&alt_ifc==0) {
    // SEE TRM 2.3.7
    // reset toggles
    RESETTOGGLE(0x02);
    RESETTOGGLE(0x86);
    // restore endpoints to default condition
    RESETFIFO(0x02);
    EP2BCL=0x80;
    SYNCDELAY;
    EP2BCL=0X80;
    SYNCDELAY;
    RESETFIFO(0x86);

    return TRUE;
 } else
    return FALSE;
}

// get/set configuration
BYTE handle_get_configuration(void) {
 return 1;
 }
BOOL handle_set_configuration(BYTE cfg) {
 return cfg==1 ? TRUE : FALSE; // we only handle cfg 1
}


// copied usb jt routines from usbjt.h
void sudav_isr(void) __interrupt (SUDAV_ISR) {

  got_sud=TRUE;
  CLEAR_SUDAV();
}

__bit on5;
__xdata WORD sofct=0;
void sof_isr (void) __interrupt (SOF_ISR) __using (1) {
    ++sofct;
    if(sofct==8000) { // about 8000 sof interrupts per second at high speed
        on5=!on5;
        if (on5) {d5on();} else {d5off();}
        sofct=0;
    }
    CLEAR_SOF();
}

void usbreset_isr(void) __interrupt (USBRESET_ISR) {
    handle_hispeed(FALSE);
    CLEAR_USBRESET();
}
void hispeed_isr(void) __interrupt (HISPEED_ISR) {
    handle_hispeed(TRUE);
    CLEAR_HISPEED();
}

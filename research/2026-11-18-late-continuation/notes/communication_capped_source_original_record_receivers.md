# Original record receivers from a preserved full source reserve

Date: 2026-11-18 UTC. Author: `/root/communication`.
Identifier: **CCR31**, version 1.
Status: conditional actual-law compensation lemma. The actual
source law and predictable true-contact selection remain premises.

CCB31 v1, blob `d9b7c19b329513d6f67fa31823f88be79d2dce56`, shows
how pre-margin capping preserves the FULL original A_h as a strict
source reserve at low true contacts. The following simple lemma
explains how that reserve pays original uncapped record receivers.
It does not identify capped curvature with uncapped curvature.

Let an actual center law have X'=C and predictable even row q in
[q_-,q_+]. On its live pretag history suppose a predictable true
contact (Y,V) of the original h has been supplied, with

    h>=0, h(t,Y,V)+Q=U_cap,
    E integral_s^(s+h)1_live A_h(t,Y,V)dt<=B/c_A,
    E[1_live U_cap(t,X_t,C_t)]<=B,
    A_h=int |delta_w^2 h(t,Y,V)|nu(dw), c_A>0.           (CCR1)

All source exits and overshoots retain their original convention.
The selection is made from the prehistory; no future-selected
receiver is assigned a source row.

Use a genuine first landing channel j(c) of fixed total rate k_tag,
as in PRM31 v2 `ac2aca0e6498f2f6b51f8ab2f83a818033e9d80f`. Its
physical mark w=c-C has density bounded above by the actual q nu,
and hence by q_+ nu. Retain any own-record submeasure Pi of those
first records. Nonnegativity gives the pointwise inequality

    h(t,Y,V+w)<= (delta_w^2 h(t,Y,V))_+ +2h(t,Y,V).     (CCR2)

First-point compensation, followed only by positive restrictions,
therefore yields

    integral h(theta,Y_-,V_-+w)dPi
       <=q_+ E integral1_gate A_h dt
                         +2 k_tag E integral1_gate h(t,Y,V)dt
       <=q_+ B/c_A+2 k_tag h B.                        (CCR3)

The entire ORIGINAL receiving h occurs here, even when it exceeds
the cap level. No equality with a capped receiver was used. The
cap's role was to produce the strict source budget (CCR1) while
preserving the true low sender and its penalty.

Since Q<=U_cap, the same first-point calculation gives

    integral QdPi<=k_tag h B,
    integral [h_original_receiver+Q]dPi
                                    <=q_+B/c_A+3k_tag hB. (CCR4)

For the DRS common minorant of mass m=(3/16)r h k_tag, the normalized
original-field height retains the structural cost
`q_+B/(c_A m)+O(B/r)`. The favorable metric normalization from PRM
is unchanged, because its Q estimate still contains the tag-rate
factor. Physical receipt times remain the original unequal times.

Thus an actual capped-envelope law with the preserved ORIGINAL
source reserve can be used for uncapped first-record receivers
without an unpaid far-tail substitution. This lemma does not create
that actual law, prove same-time communication, improve the rare
record normalization, or authorize passing a receiving estimate
to a completed noncontact point.

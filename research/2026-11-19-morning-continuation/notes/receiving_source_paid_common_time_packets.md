# Source-paid synchronization of genuine receiver packets

Date: 2026-11-19 UTC. Author: `/root/receiving`.
Identifier: **SRS32**, version 1.
Status: written auxiliary lemma and conditional comparison criterion;
independent audit requested. No common occupation component, no new
unrestricted theorem range, and no target counterexample is claimed.

This makes an extension mentioned in GTM31 Section 4 precise. A joining
of genuine asynchronous records can be moved to one physical time by
starting a NEW actual original-field law at the earlier true receiver.
The future source and full receiving reserve have a legitimate budget.
The intermediate free-characteristic bridge in RTB31 is not assigned
that budget. The rare-record height cost remains.

## 1. Exact inputs and scope

The following sources and their matching audits were read:

- PRM31 v2, `../../2026-11-18-late-continuation/notes/communication_compatible_center_first_record_budget.md`,
  blob `ac2aca0e6498f2f6b51f8ab2f83a818033e9d80f);
- PRD31 v1, `../../2026-11-18-late-continuation/notes/communication_first_record_decoder_and_carrier_cost.md`,
  blob `cee7252776e7b42cbc34835c61f67ca0969ac3bf);
- CCR31 v1, `../../2026-11-18-late-continuation/notes/communication_capped_source_original_record_receivers.md`,
  blob `4e189b543cf11e85fd41cd42313cd4c0c35d45cb);
- RTB31 v1, `../../2026-11-18-late-continuation/notes/alternative_actual_first_record_material_bridge.md`,
  blob `1d6941e6cf4c455ff34e16eb791e6a6266a8f81c).

GTM31 v1, blob `a9c07831a18d79e9a32f6da072f7a46202b77465`,
already observes that advancing the earlier receipt produces stable
noise at the lag's natural scale, without establishing contraction.
FGP31 v2 supplies the continuous original-field all-birth realization
used by its finite-grid policy. We use that realization only when its
own hypotheses are supplied; an arbitrary Borel Markov selection is
not manufactured here.

Let h_i>=0, i=0,1, be two fixed classical fields. For every permitted
birth (t,y,v), assume a Borel family of actual kinetic laws
P_i^(t,y,v) has been supplied. Before its genuine source exit tau_i,

    dY=V dt,
    jump compensator q_i(r,w)|w|^(-d-sigma)dw dr,
    0<q_-<=q_i(r,w)=q_i(r,-w)<=q_+,
    (T+L_(q_i))h_i<=A_i-R_i,      A_i>=0, R_i>=0.       (SRS1)

The row may use its own past. There is no additional velocity drift
or continuous martingale under the symmetric convention. Assume the
literal stopped source formula is justified, retaining h_i at true
receiving exits. For example FGP's fixed smooth h, sub-sigma receiving
growth and localized continuous comparison row give this interface.
This is an explicit premise in the abstract lemma.

We first allow global source laws. The local version is stated below.

## 2. The record joining and a lawful common-time extension

Let pi be a finite joining of accepted, actual record histories of
mass m>0. Its two marginals are the original retained record measures.
For history i write T_i for its true receipt time and z_i=(y_i,v_i)
for its literal ORIGINAL-field receiver. Assume

    T_i in [s,s+h],   |T_1-T_0|<=ell,
    integral h_i(T_i,z_i) dpi <= H_i.                  (SRS2)

The nonnegative source integrals H_i are UNNORMALIZED. PRM supplies
H_i<=B_i; CCR supplies
H_i<=q_+ B_i/c_A+2 k_tag h B_i for its capped source interface.

Set S=max(T_0,T_1). Conditional on the entire joined record packet,
start an independent P_i^(T_i,z_i) future for duration S-T_i. The
later receiver has duration zero. This is a product of supplied
Borel probability kernels on the already joined packet, hence is
a well-defined finite measure of mass m.

No common filtration before the two receipts is asserted. In
particular this does not reinterpret a noncoadapted record joining
as a coadapted coupling. Conditional on each birth packet the
duration is known before the NEW future is sampled. Therefore its
own stopped source formula applies for that deterministic duration.
Integrating that formula gives

    integral E[h_i(S wedge tau_i,Z_i)
                 + integral_(T_i)^(S wedge tau_i) R_i dr] dpi
       <=H_i+A_i integral (S wedge tau_i-T_i) dpi
       <=H_i+A_i m ell.                               (SRS3)

At a local exit the first term is the true original h_i at the exit
receiver. It is not replaced by zero or by a capped value. Discarding
the failed packet from the SUCCESS submeasure is legitimate only
after retaining this nonnegative term in SRS3.

Thus the successful paired packets have the SAME physical time S,
and

    integral_success [h_0(S,Z_0)+h_1(S,Z_1)]
       <=H_0+H_1+(A_0+A_1)m ell.                      (SRS4)

Every continued R_i, including a full original-curvature reserve,
is paid by the SAME right side. This is a receiving-born packet
law. It is generally neither of the old center occupation laws nor
RTB's free-characteristic bridge.

## 3. Stable fluctuations during the genuine continuation

For an actual future born at (t,y,v), put

    M_u=V_(t+u)-v,
    N_u=Y_(t+u)-y-u v=integral_0^u M_r dr.

For a deterministic a>=0, the even-row large-mark/small-martingale
split gives

    P(sup_(u<=a)|M_u|>r)<=min(1,C q_+ a r^(-sigma)).     (SRS5)

One way to verify the bound is to count marks |w|>r/4 and use
Doob's L2 maximal inequality on the compensated smaller marks.
The large rate is at most C q_+ r^(-sigma); the small quadratic
variation is at most C q_+ a r^(2-sigma). No future conditioning
or coefficient derivative appears.

Consequently, for 0<p<sigma,

    E sup_(u<=a)|M_u|^p<=C_(d,sigma,p)(q_+ a)^(p/sigma),
    E |N_a|^(p/(1+sigma))
                    <=C a^(p/sigma).                 (SRS6)

The second follows from |N_a|<=a sup|M| and the first with
exponent p/(1+sigma). Constants absorb the fixed q_+.
At a=0 both statements mean zero. These estimates remain available
for the local problem after any conservative admissible extension
past the actual exit; the extension is used ONLY for an upper
fluctuation estimate, never for the source after that exit.

The packet's random duration is fixed conditionally before its
new future is sampled. Thus SRS5--6 apply conditional on that
packet and may then be integrated. In particular their contributions
are proportional to integral |T_1-T_0|^(p/sigma) dpi; the weaker
m ell^(p/sigma) bound requires only SRS2.

## 4. Matched focused intercepts and the exact common-time geometry

This section uses the scalar PRM construction; the algebra itself
is valid in every dimension if corresponding vector record labels
have been supplied. Let a_i,d_i be the true free offsets at receipt,
and let the paired common label be (beta,c). PRM gives

    v_i=c-d_i,
    y_i-(T_i-T_*)v_i=beta+(T_*-s)c-a_i.                (SRS7)

Put F=max_(t in [s,s+h])|t-T_*|. The two deterministic free endpoints
at S differ by

    v_1-v_0=d_0-d_1,
    [y_1+(S-T_1)v_1]-[y_0+(S-T_0)v_0]
                         =a_0-a_1+(S-T_*)(d_0-d_1).   (SRS8)

The large c cancels. The genuine endpoint adds (N_i,M_i) from the
new future, with at most one nonzero continuation. Define the
same-time kinetic gauge

    D=|V_1(S)-V_0(S)|+|Y_1(S)-Y_0(S)|^(1/(1+sigma)).

For 0<p<min(1,sigma), concavity and SRS6--8 give

    integral_success D^p dpi
      <=C integral [ |a_0-a_1|^(p/(1+sigma))
                    +|d_0-d_1|^p
                    +F^(p/(1+sigma))|d_0-d_1|^(p/(1+sigma))
                    +|T_1-T_0|^(p/sigma)] dpi.          (SRS9)

For PRM's equal source masses r and budgets B_i, put
B=B_0+B_1. Its actual first-point metric bounds imply

    (1/m)integral |a_0-a_1|^2 dpi<=C delta B/r,
    (1/m)integral |d_0-d_1|^2 dpi<=C B/(b r).

Therefore

    (1/m)integral_success D^p dpi <= K_p,

    K_p=C[(delta B/r)^(p/(2(1+sigma)))
             +(B/(br))^(p/2)
             +(F^2 B/(br))^(p/(2(1+sigma)))
             +(1/m)integral |T_1-T_0|^(p/sigma) dpi].   (SRS10)

The last term can be replaced by ell^(p/sigma).
The metric-rate cancellation survives the common-time extension.
This does NOT cancel H_i/m in the separate receiving-height ledger.

## 5. Honest local failure and a direct finite-packet criterion

Suppose a retained packet lies in a compact such that each birth's
deterministic free segment until S stays inside the original
source region, at distance at least r_x in position and r_v in
velocity from its lateral boundary. Assume the whole segment also
lies in the source time strip. Put

    a_*=min(r_v,r_x/ell)

with the natural convention a_*=r_v when ell=0. Apart from fixed
dimensional norm constants, SRS5 gives

    failed packet mass <=C m q_+ ell a_*^(-sigma).      (SRS11)

One may instead supply any sharper true-exit estimate. Packets
outside that deterministic source-safe compact have their actual
excluded mass charged separately; the metric bound does not by
itself certify source validity. All failed source receivers remain
in SRS3.

Let e be total failure mass divided by m, and write
Hbar=(H_0+H_1)/m+(A_0+A_1)ell.
For any L_h,D_*>0 the successful packets with total height at most
L_h and D<=D_* have mass at least

    m[1-e-Hbar/L_h-K_p/D_*^p].                         (SRS12)

This is simply Markov's inequality applied to SRS4 and SRS10,
after the source formula has paid the literal failed exits.

A more efficient conditional sharp-profile criterion avoids a
height cutoff altogether. Suppose, on each successful paired
same-time point, the ORIGINAL native fields supply

    1<=D^alpha+alpha[h_0(S,Z_0)+h_1(S,Z_1)+C_b],        (SRS13)

with a fixed C_b>=0. This interface is an ADDITIONAL stated
hypothesis, not a consequence of the abstract source law.
For 0<alpha<=p, Holder's inequality on the successful submeasure
and SRS4 give

    1-e <= (1-e)^(1-alpha/p) K_p^(alpha/p)
                          +alpha[Hbar+C_b(1-e)].       (SRS14)

Write q=1-e>0. Dividing SRS14 by q shows that a sufficient
first-order contradiction criterion is

    (1/p)log(K_p/q)+Hbar/q+C_b<0.                      (SRS15)

All parameters in this criterion are fixed before alpha tends
to zero. Indeed (K_p/q)^(alpha/p)
=1+(alpha/p)log(K_p/q)+O(alpha^2). An alpha-independent failed
fraction is permitted: the SAME successful mass q occurs on both
sides of SRS14. It must be retained rather than discarded.

More generally suppose q may depend on the native stage but
q>=q_*>0 uniformly, with fixed upper bounds K_p and Hbar. It
suffices that SRS15 hold at q=q_*: its left side decreases with
q, and the Taylor remainder is uniform on [q_*,1]. Thus no
requirement e=o(alpha) is introduced. At e=0 the criterion reduces
to (1/p)log K_p+Hbar+C_b<0. This clarification follows the root
review. The finite-cutoff criterion SRS12 can be preferable when
the native comparison directly supplies a strict separation at
fixed height.

## 6. What is new, and why it does not yet close the target

The packet construction pays original receiver-born source work at
a genuine COMMON physical time. It does not pay work on the
off-law straight segment. It explicitly preserves all-birth
measurability, conditional future laws, literal exits, the full
original receiver, and the large-velocity cancellation.

The currently available PRM/CCR estimates still have a quantitative
conflict. At a fixed scalar stage, making the worst lag ell small
asks for c of order ell^(-1), and its explicit common mass satisfies
m of order ell^sigma. To make the stable continuation's natural
distance smaller than exp(-L), its displayed sufficient bound asks
for ell of order exp(-sigma L). The resulting worst available
normalized original-height bound grows like exp(sigma^2 L), while
the sharp comparison's logarithmic gain is only proportional to L.

This is a limitation of these bounds, NOT an actual-loss lower
bound or a theorem that every source-sensitive joining fails.
In particular, better ACTUAL accepted heights, a better conditional
lag joining, or a source-dependent continuation can improve the
certificate. SRS15 gives a precise place to insert such information.
It does not authorize combining PRD's bounded-velocity raw-decoder
rate cancellation with a high-speed receiving height.

The next concrete action is to control the joint receiving-height
and lag functional on these actual packets, rather than bounding
its two terms separately by H_i/m and the worst lag. A full closure
would require a uniform negative logarithmic-distance balance
after the complete native source and true-exit ledger.

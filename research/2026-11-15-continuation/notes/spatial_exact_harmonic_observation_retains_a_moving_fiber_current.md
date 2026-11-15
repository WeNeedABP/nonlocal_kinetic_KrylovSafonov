# Observing the exact harmonic value retains a moving-fiber current

Date: 2026-11-15 UTC. Author: /root/spatial_trace.
Abbreviation: **EHO**, version 1.
Status: exact smooth-test ledger and conditional posterior specialization;
independent audit requested. No smoothness of an exact-H posterior is
assumed, and no current absorption is claimed.

Parent proposed augmenting the fine observation by the exact sheared
harmonic value, to remove that coordinate's receiver refit. The value
does become observable. Its time-dependent level sets, however, create
an additional transport covariance. The exact source/fine information
survives, but the new covariance and the native-coordinate receiving
refit require an estimate. This note identifies both with their full
physical row and gives a finite test ledger without an unproved
posterior chain rule.

## 1. The observation and what it reveals

Fix a BPE cohort with s,e,T revealed. Write

    y_r=(X_r-r V_r,V_r),
    h(r,z)=eta+(1-2eta)H_e(r,z),
    H_e(r,z)=U(r,x-(T-r)e,v+e),
    h_0=h,       h_1=1-h.

Retain the actual q^(g_e) law and the same fixed independent Student
noise N in free coordinates. The augmented observation at time r is

    O_r=(o_r,h_r)=(y_r+N,h(r,Z_r)).                 (EHO1)

The immutable label is hidden. Since e is already revealed, adding
the exact SHEARED STATE S_e^T(r)Z_r instead would reveal Z_r by an
invertible affine map; that would remove the original observation
smoothing. Hiding e would be a different prior/observation problem
and would require its own covariance and source accounting. EHO1
is the nontrivial scalar augmentation of the current BPE convention.

Use BPE's native clipped upper pair p_i and generalized divergence

    Phi(p_0,p_1,h)=d(p_0|h)+d(p_1|1-h).

Every p_i and h_i lies in [eta,1-eta]. If

    u_i(r,o,h)=E[p_i(r,Z_r)|O_r=(o,h)],

then the augmented projected entropy is

    E_aug(r)=int Phi(u_0,u_1,h) m_r(do,dh),          (EHO2)

defined using conditional expectations on the actual finite prior.
No density in h is needed for this definition. Because h is EXACTLY
observable, the Jensen deficit has the particularly simple identity

    E Phi(p_0,p_1,h)-E_aug(r)
                      =E sum_i d(p_i|u_i).         (EHO3)

Thus only native-coordinate conditional entropy occurs in this
algebraic difference. Identity EHO3 does not provide its time
derivative or a bound on the receiver refit.

Adding h can only decrease the same-prior binary Bayes risk. Hence
BPE21's positive source floor remains available with this augmented
observation and the SAME source prior. Jensen still bounds its
terminal face by BPE14. No modulus of a Bellman field is used here.

## 2. Exact physical motion of the added coordinate

Write the actual, reference and signed transformed rows as

    c=q g_e(v+w)/g_e(v),
    d_row=q_e g_e(v+w)/g_e(v),       b_row=c-d_row.

The notation L_(d_row) means the complete canonical q_e^(g_e)
generator in velocity, with its paired original marks. The kinetic
transport D_0=partial_r+v.grad_x obeys

    D_0 y=0,
    D_0 h=-L_(d_row)h,                             (EHO4)

because h is harmonic for q_e^(g_e). In particular h is not a
stationary observation coordinate between physical jumps.

For a mark w,

    ell_rw=(-rw,w),
    O_+=(o+ell_rw,h_+),      h_+=h(r,z+(0,w)).       (EHO5)

The second receiving coordinate depends on the ACTUAL latent sender
z as well as w. It is generally not a deterministic function of
(o,h,w). Its conditional jump measure can be disintegrated, but may
not be replaced by the fixed translation kernel used in the original
NPP free-coordinate observation. No projected process is substituted
for the native law in this note.

## 3. A rigorous finite ledger for any smooth posterior test

Choose arbitrary smooth functions a_i(r,o,h) in [eta,1-eta], with
bounded first and second derivatives on the fixed strip. They need
not be conditional means. Put

    A=(a_0,a_1,h),       V=(p_0,p_1,h),
    E_0=V-A=(p_0-a_0,p_1-a_1,0).

Define the full affine support of Phi at A by

    L_A(V')=Phi(A)+grad Phi(A).(V'-A).

At the current state this has the explicit form

    L_A(V)=sum_i[p_i log(a_i/h_i)-a_i+h_i].         (EHO6)

The support functional is F_a(r)=E L_A(V), on the actual cohort and
noise law. For the receiving point in EHO5 put

    a_i+=a_i(r,o+ell_rw,h_+),
    A_+=(a_0+,a_1+,h_+),
    E_+=V_+-A_+.

Let k=1-2eta and let K_i be the e-ground Bellman losses, so the
native p_i have finite-variation parts -k dK_i. Define the complete
grouped mark current

    J_a=E int {
       c[L_(A_+)(V_+)-L_A(V_+)]
          +b_row grad Phi(A).(V_+-V)}nu(dw).        (EHO7)

Then the exact physical-time identity is

    F_a(T)-F_a(s)
       =int_s^T [J_a+A_time+T_h]dr + Err_native,    (EHO8)

where

    A_time=E sum_i(p_i-a_i) partial_r log a_i,

    T_h=-E sum_i(p_i-a_i)
                    partial_h log(a_i/h_i) L_(d_row)h,
                                                           (EHO9)

and the full native term is

    Err_native=
       -E int_s^T sum_i log(a_i/h_i)L_(b_row)p_i dr
       -k E sum_i int_s^T log(a_i/h_i)dK_i.         (EHO10)

In A_time the derivative holds (o,h) fixed. In T_h it is the total
derivative of log(a_i(r,o,h)/h_i) with respect to the added coordinate.
All original source and anchor averages can be applied afterward.

### Derivation

First use the product/chain rule on the smooth coefficients in the
support expression EHO6 and on the actual semimartingales p_i.
The explicit derivative in a_i contributes
(p_i-a_i) partial_r log a_i. The deterministic transport of h
contributes the corresponding partial_h term, using EHO4. Add the
complete physical mark action on L_A(V).

To check the less immediate h coefficient, at fixed p one has

    partial_h L_A(V)-partial_h Phi(A)
          =sum_i(p_i-a_i) partial_h log(a_i/h_i).   (EHO11)

The term partial_h Phi(A)L_(b_row)h combines with the native
coordinate actions to form b_row grad Phi(A).Delta V in EHO7.
The leftover in EHO11 multiplies D_0 h=-L_(d_row)h, giving the
MINUS sign and the exact coefficient in T_h. Subtracting the
native L_(b_row)p_i terms and retaining -k dK_i gives EHO10.

This derivation is an ordinary smooth-test identity. The native
limit fields enter only linearly in the support, so their established
semimartingale decompositions and full brackets suffice. At fixed
stage H_e is smooth with the bounded generator and derivatives
needed for the composed tests. Positive eta and the bounded test
derivatives give finite paired small-mark actions; the full natural
large-mark rate is bounded. Localization may therefore be removed.
No entropy chain rule for an irregular posterior is being invoked.

EGB/BPE pay EHO10 after all sources by C_R L_eta d, because
|log(a_i/h_i)|<=L_eta and the full native curvature/loss is linear.
No such structural bound has been proved here for A_time or T_h.

## 4. Positive jump form and the retained native refit

Pointwise affine-support algebra rewrites EHO7 as Z_a+S_a+R_a:

    Z_a=E int b_row[Phi(A_+)-Phi(A)]nu,

    S_a=E int d_row B_Phi(A_+|A)nu >=0,

    R_a=E int {
       c[grad Phi(A_+)-grad Phi(A)].E_+
          +b_row grad Phi(A).(E_+-E_0)}nu.          (EHO12)

The Bregman row is the full positive q_e^(g_e) row. The H components
of E_0,E_+ are exactly zero. Nevertheless the two native components
of E_+ are centered under the ordinary receiving-time posterior,
not under a sender-biased jump prior. Their contribution does not
vanish merely because H is observed.

All terms in EHO12 use the latent-dependent receiving h_+ from
EHO5. R_a is a grouped canonical full-mark current. Its separate
infinite-rate fragments must not be integrated independently.
This is a complete test ledger, not a fixed-translation output
generator in (o,h).

## 5. What a smooth exact posterior would imply

IF the actual posterior u_i has the smoothness and integrability
required for the preceding test calculation, take a_i=u_i. Conditional
centering then kills A_time, but the extra term is exactly

    T_h=-int m_r(do,dh) sum_i partial_h log(u_i/h_i)
                 Cov(p_i,L_(d_row)h | O_r=(o,h)).   (EHO13)

The conditioning uses the original actual prior, not a replacement
Markov law. Nothing in conditional centering makes this covariance
zero: L_(d_row)h can vary along a fiber on which O and h are fixed.

The source/fine faces and the native term would then reduce the
augmented problem to a lower bound on

    <Z_u+R_u+T_h>

relative to the retained <S_u>. There is no H posterior error, but
its moving level sets have produced the additional current EHO13.
The bounded native scores in EHO10 do not bound the derivative
partial_h log(u_i/h_i). BPE's native entropy pays actual changes
of p_i along physical marks; it is not already an estimate for this
same-state conditional covariance or for that derivative.

Without the stated posterior regularity, EHO13 is a candidate weak
normal-trace expression, not a justified classical integral. The
exact posterior may have atoms or singular dependence in h. Smooth
approximation of a_i would require control of the A_time and T_h
limits. The always-valid result is the variational formula EHO2--3
and the finite smooth-test ledger EHO8--12, with both terms retained.

Adding a positive noise in the H coordinate restores smooth
posterior formulas at that positive scale, but then H is no longer
exactly observed; its receiving refit and the actual regularization
cost must return. No zero-noise passage or inverse-scale payment is
asserted here.

## Exact sources and provenance

- BPE v1, `spatial_full_bellman_pair_entropy_and_linear_logarithmic_sector.md`,
  `1ac81b413e41d63945a4085f73d8ab642060fa73`: actual pair, source/fine
  faces, generalized divergence and grouped posterior gate BPE22.
- EGB v1, `a02cad54e21abbcb7efa8b671d65d4f724f5f842`:
  e-ground costs and actual literal-source comparison.
- NPP v1, `7e18164e52b2ae92a06a9efd957d61b02a9c0297`, audit
  `d7034d0933d3595af38e0caac4be0c2387bab11e`: original perspective
  current and the source-risk lemma.
- NRE v1, `8d185f432e44d26ada0ae25adb15f09420c35fca`, audit
  `28c9ce1908c6c93b5990b3c16ff3c1ca325e63fc`: actual harmonic shear,
  full canonical row conventions and bounded native scores.

Parent proposed the exact-H augmentation. /root/lag_flux independently
checked the sign and coefficient in EHO11--13 after the derivation:
the difference of the h derivatives is exactly the displayed
native-error-weighted score derivative, multiplied by -L_(d_row)h.
That shared algebra check is disclosed; a full independent audit
of this frozen note is requested separately.

This is a precise relocation of the still-unpaid current, not a
counterexample to a native communication estimate. The unrestricted
target remains unresolved. Fixed window: 2026-11-15 14:37:22 UTC
through 2026-11-16 00:37:22 UTC.

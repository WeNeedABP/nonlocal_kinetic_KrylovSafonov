# The future product resolvent has a paid combined generator and matching square

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **FOP**, version 1.
Status: proved same-observation product identities and native work bounds;
independent audit requested. The remaining cross-prior variance is explicit.

This uses FOK's future-sampled observation, whose immutable-bit fine
budget is already uniform. A second positive product resolvent transports
the SAME receiving regularization through that observation. Its normalized
field has an exact full generator and a positive matching square, without
splitting an unavailable instantaneous receiver transport from collision.
The remaining conditional-variance source is the FOK cross-prior loss.

## 1. Two positive kernels and the normalized field

Use FOK v1, exact blob 614a362d7bc7141b57123b585efe676eeb96247a, with
the original q law, T fixed, t_b=T-tau_f, complete IRA kernel H_T,
future sampling law rho_t INCLUDING its terminal atom, and future
kernel Z_T. In this note a separate fixed velocity smoothing age
epsilon_v>0 is used; it is not the observation Gaussian epsilon.

Let B=H_(epsilon_v) be EGR/SVS's SAME velocity regularization of the
native upper Bellman field. Its original-ground value and curvature
budgets are the stable version of RFM6--7. At a current parent and
output define the second kernel

    J_T(t,x,v;f)
       =g(v)/z int K_(A tau)(y)k(v+y)
          phi_epsilon(f-x-tau(v+y)) B(t,x,v+y)dy,
    b_0(t,z;f)=J_T/H_T,                               (FOP1)

where tau=T-t. Thus 0<=J_T<=H_T and 0<=b_0<=1. At positive
Gaussian floor b_0 is the reference-conditional receiving field;
it is not the unconditional posterior of I. At zero Gaussian floor
it is simply B(t,x,(f-x)/tau). No reference variable is newly observed.

Transport the two kernels through the SAME actual future law:

    V_T(t,z;f)=int P^q_(t,s)J_T(s,.,f)(z)rho_t(ds),
    Z_T(t,z;f)=int P^q_(t,s)H_T(s,.,f)(z)rho_t(ds),
    G_T=V_T/Z_T.                                     (FOP2)

Then 0<=G_T<=1. Positivity of the observation makes Z_T positive
where needed; zero total source mass is handled separately. The
terminal conditions are V_T(t_b)=J_T(t_b), Z_T(t_b)=H_T(t_b),
so G_T(t_b)=b_0(t_b). The terminal atom has not been discarded.

The two complete backward equations are

    D_q V_T=kappa(V_T-J_T),
    D_q Z_T=kappa(Z_T-H_T).                           (FOP3)

For the full product-ground operator define

    D_(q^Z)G=[D_q(Z_TG)-G D_q Z_T]/Z_T,
    q^Z(t,z,w;f)=q(t,z,w)Z_T(t,x,v+w;f)/Z_T(t,x,v;f).  (FOP4)

The transport remains v.grad_x, and the canonical small drift is
included in this quotient identity. Every large receiver remains.
Equations FOP2--4 give the EXACT combined generator

    D_(q^Z)G=kappa(H_T/Z_T)(G-b_0).                    (FOP5)

No separate T_WG or L_(q_W)G trace is asserted. This is an operator
on the original CURRENT parent variables at fixed output f.

## 2. Uniform same-parent native value fidelity

Write the future-kernel colored ensemble as

    dN_Z(t,z,i,f)=Z_T(t,z;f)dM_(t,i)(z)df,
    dN_H(t,z,i,f)=H_T(t,z;f)dM_(t,i)(z)df.             (FOP6)

For a binary i, positivity gives the exact identity

    Z_T |G-i|
       =int P^q_(t,s)[H_T(s)|b_0(s)-i|](z)rho_t(ds).   (FOP7)

Moreover

    H_T|b_0-i|
       =g(v)/z int K_(A tau)(y)k(v+y)
           phi_epsilon(f-x-tau(v+y))|B(t,x,v+y)-i|dy.  (FOP8)

Thus FOP8 is the original complete receiving-value error, with
its original parent, bit, and ground; it is paid by IRA10 and
the stable version of RFM6--7.

For the hazards used below, rho_t depends only on the remaining
horizon tau and the fixed terminal floor. At each fixed tau,
integrate FOP7 over the original M_t and the bounded T strip.
The colored domination M_tP^q_(t,s)<=M_s retains the bit and only
adds nonnegative genuinely later first births. At each fixed remaining
horizon r=T-s, change T to physical time s and use the native receiving
budget. Averaging the resulting bound against the probability rho_t
proves

    int_T int |G-I|dN_Z <=C_(epsilon_v) d_j
                         for each fixed tau,          (FOP9)

uniformly in tau, tau_f, and the critical hazard constant when that
constant stays in a fixed bounded range. The same assertion holds
with squares. This is a horizon-averaged bound, not an instantaneous
physical-time estimate.

Consequently the conditional variance of G under N_Z has the same
constant fine budget as FOK's immutable-bit risk, up to
C_(epsilon_v) d_j M on the prescribed finite logarithmic ranges.
The immutable-bit fine theorem itself remains FOK11 with its constants
independent of this auxiliary field. No unproved field modulus is used.

## 3. Exact positive energy identity

Let

    E_I(t)=sum_i int Z_T(t,z;f)|G(t,z;f)-i|^2 dM_(t,i)(z)df,
    Gamma_(q^Z)G=int q^Z(w)|G(v+w)-G(v)|^2 nu(dw).

The original source equation, FOP3, and the full nonlocal product
rule give

    dE_I/dt
      =int Gamma_(q^Z)G dN_Z +kappa E_I
         +kappa int [(G-b_0)^2-(b_0-I)^2]dN_H
         +S_I^Z,                                    (FOP10)

    S_I^Z=sum_i int Z_T|G-i|^2 dB_(t,i)^orig df>=0.

The algebra is exact:
2(G-i)(G-b_0)-(G-i)^2=(G-b_0)^2-(b_0-i)^2.
In particular integrating from the zero original population at t=a
to t_b yields the nonnegative work identity

    int_a^t_b [int Gamma_(q^Z)G dN_Z
                   +kappa E_I+kappa int(G-b_0)^2dN_H+S_I^Z]dt
      =E_I(t_b)+int_a^t_b kappa int(b_0-I)^2dN_H dt.   (FOP11)

All integrals also include f. This is a full physical receiving
square and a matching square at the ORIGINAL IRA ensemble. It
does not use an instantaneous receiving curvature bound for B.

Here is a probability justification that does not presume a globally
bounded quotient derivative. A source at time s follows the full
original q law and is sampled at the hazard time from FOK2, including
the terminal atom. The future output is weighted by H_T at that
sampling time. Conditional on current phase and f before sampling,
G is the conditional expectation of the bounded terminal target b_0.
The conditioned pre-sampling process has full velocity row q^Z,
with the canonical drift, and sampling hazard kappa H_T/Z_T.
At sampling it reveals the value b_0. Its bounded-martingale square
identity contains the full q^Z jump square and the nonnegative
sampling square (G-b_0)^2.

To obtain the CURRENT parent population M_t at every t, use the
positive source B_t^orig+kappa(t)M_t for this killed construction.
The killed phase equation is then
partial_t M=L_q^*M-kappa M+B^orig+kappa M,
which is exactly the original equation. The extra source is only
bookkeeping for the observation genealogy; it does not replace the
physical parent law or its native fidelity. Its positive error face
is precisely kappa E_I in FOP10--11. At a fixed prefix all source
masses and hazard integrals are finite. Integrating the bounded
conditional martingale identities proves FOP11 and the full-mark
passage by nonnegative compensation. It does not assert an unrelated
conservative q^Z law beyond the sampling time.

Equivalently, at the fixed smooth native stage the pointwise identity

    L_q(V_T^2/Z_T)-2G L_qV_T+G^2 L_qZ_T
                         =Z_T Gamma_(q^Z)G

gives the same result by localization. The positive conditioned
construction specifies the global boundary terms and avoids
discarding a large receiver or a sampling endpoint.

## 4. Native payment and a concrete combined-generator trace

Take FOK's critical hazard kappa=c/(tau z), c>0 fixed. The receiving
error in FOP8, horizon-averaged at each tau, is at most
C_(epsilon_v) d_j. The terminal error E_I(t_b) is exactly the
same receiving field error at tau_f. Therefore FOP11 gives

    int_T int_a^t_b [int Gamma_(q^Z)G dN_Z
                    +kappa E_I+kappa int(G-b_0)^2dN_H+S_I^Z]dt
       <=C_(epsilon_v,c) d_j
                       [1+log(z(tau_f)/z(H))].         (FOP12)

Changing fixed coarse endpoints only changes the harmless constant.
This is a logarithmic-in-the-fine-logarithm work cost, with the
terminal atom and literal sources still present.

By FOP5 and Cauchy--Schwarz,

    int |D_(q^Z)G|dN_Z
              =kappa int |G-b_0|dN_H.                (FOP13)

Its integrated fixed-prefix absolute value is bounded by the square
root of the matching work in FOP12 times the square root of
int kappa N_H(1). The latter is at most a structural multiple of
1+log(z_f/z_coarse). Thus it tends to zero in the fixed-prefix
native order. A bounded test may depend on the original posterior,
the field, or the latent current state. No derivative of that test
is needed for this absolute full-generator bound.

The critical multiplier z is a different matter. At a fixed prefix
it is bounded and may be inserted, retaining the corresponding
z_f factor. FOP12 is not a claim that this critical weighted work
is uniformly small on every simultaneously growing fine range.

## 5. The full conditional-variance ledger and remaining signed term

Let

    b_Z(f)=E_(N_Z)[G|F=f],
    V_G=int (G-b_Z(F))^2dN_Z.

The same perspective/product calculation gives the exact FORWARD
conditional-variance identity

    dV_G/dt
      =int Gamma_(q^Z)G dN_Z +kappa V_G
        +kappa int[(G-b_0)^2-(b_0-b_Z(F))^2]dN_H
        +S_G^Z,                                    (FOP14)

where S_G^Z is the literal original birth integral of
Z_T(G-b_Z(F))^2. The conditional centering removes the time derivative
of b_Z; no time score of the posterior is estimated.

After reversing time, the two work forms in FOP14 have favorable
negative signs, but the forcing loss

    kappa int (b_0-b_Z(F))^2dN_H                     (FOP15)

is positive. Native fidelity identifies b_0 with I under N_H and G
with I under N_Z only with their respective measures. It does not
identify the two output posteriors. Thus FOP15 is, up to the stated
fixed-prefix native errors, exactly
kappa Loss_p(tilde u) from FOK18, including its positive refit.

At a fixed positive prefix this statement can be made quantitatively
by the compact-output lower/absolute-tail bounds used in PME and FOK.
More directly, one may keep FOP15 unchanged; it is an exact nonnegative
term and no cross-measure replacement is required for FOP14.
The negative matching square alone does not dominate it:
(G-b_0)^2 may be tiny although b_0 and b_Z differ by an order-one
unresolved bit at the current output.

Accordingly the product-resolvent calculation DOES give a legitimate
receiver-forcing interface with a paid COMPLETE generator, full bracket,
and matching square. It avoids inventing separate T_WG or L_(q_W)G
estimates. Its remaining obligation is the exact cross-prior conditional
loss FOP15, or an additional signed source/pressure estimate for it.
Replacing that loss by its own refitted minimum would discard a
nonnegative calibration term. No target resolution is claimed.

Exact additional inputs: EGR 56ddb7ee761b624b06bf5d1f059e15b685faab4e;
RFM 1951095a5668be709884e1e06e2d21cfcbed7d55; NLA/NGB and SVS at
the versions bound in those files. The positive product construction
was derived here after /root requested a fixed-output resolvent test.


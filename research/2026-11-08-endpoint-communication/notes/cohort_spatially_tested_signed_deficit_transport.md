# A spatially tested signed cohort balance with its actual transport measure

Date: 2026-11-08. Author: `/root/cohort_decoder`. Abbreviation: SST.
Status: auxiliary actual-law transport identity; independent audit requested.
The exact target remains unresolved. The observable is SAC's own concave
phase deficit, not an identified spatial decoder or Bayes perspective.

## 1. Inputs, the extra true exit, and scope

Use SAC, `cohort_signed_concave_deficit_age_cancellation.md`, frozen blob
`6094c539846546fa32247ed72f1d06f110a75448`, including its exact OEG/QOC
sources and parameter order. Its matching root audit is
`../audits/root_audit_signed_cohort_age_cancellation.md`. The present
argument reconstructs the additional spatial-test step directly.

Fix one tag's unchanged actual law and write

    R_a(t,z)=min(U(t,z)/a,1),   epsilon=D_n/a.

Here U>=0 globally, including true postjump exit points. The actual
annular source has probability mark density g_B, rate
kappa_B=c_* B^(-sigma), and g_B<=C B^sigma nu, exactly as in SAC3.
The probability age density k has mean at most h. Put
F(u)=int_0^u k and barF=1-F.

Choose a finite velocity bound R_v containing the initial velocity
support, and make the additional genuine stopping time

    tau_R=inf{t>=0: |V_t|>R_v},
    zeta^R=zeta_n wedge tau_R.                         (SST1)

All subsequent alive indicators use zeta^R. The physical process and
its source stream continue unchanged after this time; only the
displayed populations are stopped. No jump is censored, and the
overshooting postjump velocity is the actual exit velocity. The full
conditional U inequality applies at this additional stopping time.
Its nonnegative exit value is retained. Its stopped moment and
curvature bounds are still at most C_T D_n; no new native error is
introduced by this stopping operation.

Let psi(t,x)>=0 be bounded and C1 on [0,T] times position space,
with bounded first derivatives. Define

    L_R(psi)=||partial_t psi||_infinity
                              +R_v||grad_x psi||_infinity.

Since X is continuous and X'=V almost everywhere, for a source s
whose prestate is alive and every t>s,

    |psi(t wedge zeta^R,X_(t wedge zeta^R))-psi(s,X_s)|
                          <=L_R(psi)(t wedge zeta^R-s). (SST2)

If the source itself exits, the right side and the difference are
zero. At a later jump exit, the large POSTvelocity causes no
spatial jump; the integrand velocity before exit is bounded by R_v.
This is why SST2 holds at every sigma in (0,2), without a global
first moment of the velocity or an exit-overshoot truncation.

## 2. Old, cohort, exit, and birth observables

The old scalar observable is

    rho_psi(t)=E[1_(t<zeta^R) psi(t,X_t) R_a(t,Z_t)].

The alive normalized cohort and its exit observable are

    c_psi(t)=(1/kappa_B) E sum_(0<s<t, s source)
       1_(s<=zeta^R) k(t-s)1_(t<zeta^R)
                                      psi(t,X_t) R_a(t,Z_t),

    x_psi(t)=(1/kappa_B) E sum_(0<s<t, s source)
       1_(s<=zeta^R) k(t-s)1_(zeta^R<=t)
                           psi(zeta^R,X_zeta^R) R_a(zeta^R,Z_zeta^R).
                                                               (SST3)

The notation s<=zeta^R again means prebirth survival, so exit at
birth is included in x_psi. All later exits are included as well.

The exact signed receiving increment is

    J_(B,psi)(s)=E[1_(s<zeta^R) psi(s,X_s)
         int g_B(w)(R_a(s,X_s,V_s+w)-R_a(s,Z_s))dw].  (SST4)

Because a velocity jump does not change X, the same psi(s,X_s)
multiplies BOTH the old and receiving values, including an exiting
mark. SAC's even pairing and concavity therefore give

    int_0^T (J_(B,psi)(s))_+ ds
                     <=C_T ||psi||_infinity B^sigma epsilon. (SST5)

This is not an estimate of each pathwise positive increment.

## 3. The actual positive source-to-current measure

Define a finite nonnegative measure M_h on physical spacetime and
velocity by its action on a nonnegative Borel function f:

    int f(l,x,v) dM_h
      =(1/kappa_B) E sum_(0<s<T, s source)1_(s<=zeta^R)
        int_s^T k(t-s) R_a(t wedge zeta^R,Z_(t wedge zeta^R))
                  int_s^(t wedge zeta^R) f(l,X_l,V_l)dl dt.
                                                               (SST6)

An inner integral is zero for a source that has already exited at
birth. This is a measure of genuine path segments of the original
law. Its weight is the terminal stopped own-deficit observable for
that source and age. No Markov closure or adaptedness of that
terminal weight is asserted or needed for this definition.

It has the following paid mass and support:

    |M_h| <= C_T h epsilon,
    M_h{|v|>R_v}=0.                                  (SST7)

To prove the mass bound, bound each segment length by u=t-s and
apply SAC5 conditionally after the source. The resulting endpoint
term is u times the birth value R_a(s,Z_s). The normalized total
birth value is at most C_T epsilon, by SAC's compensation and even
receiving estimate. Integration against u k(u) costs at most h.
The future drift term is bounded by

    (C_T/a)u^2[alpha(q(Z_s)+b r^(2-sigma))+eta_n].

On the finite horizon u<=T, its age integral costs at most T h.
Normalized compensation and the original q moments bound its
remaining birth integral by C_T D_n. Thus both contributions are
at most C_T h epsilon, uniformly in B, kappa_B and the age density.
Preexit velocities in the segment integral obey |V_l|<=R_v for
almost every l, proving the support assertion. In particular

    |int (partial_t psi+v.grad_x psi)dM_h|
                                  <=C_T h epsilon L_R(psi). (SST8)

The actual transport measure has been supplied before this current
is estimated. There is no inference from a binary spatial label to
an affine velocity carrier.

## 4. Conditional balance and its exact signs

At a source s, multiply the stopped conditional SAC5 inequality by
the nonnegative prebirth spatial factor psi(s,X_s). To change that
factor to the actual endpoint factor, use the exact identity

    psi(t wedge zeta^R,X_(t wedge zeta^R))-psi(s,X_s)
      =int_s^(t wedge zeta^R)
                 (partial_l psi+V_l.grad_x psi)(l,X_l)dl. (SST9)

Multiply by the stopped endpoint R_a, sum the actual sources, and
integrate their ages. Predictable compensation at birth gives the
old-plus-receiving increment rho_psi+J_(B,psi). It has no omitted
receiver-validity flag, because the exit value was included in
x_psi.

For clarity define the nonnegative allowance

    E_psi=(1/(kappa_B a)) E sum_(0<s<T, s source)1_(s<=zeta^R)
        int_s^T k(t-s) psi(s,X_s)
                         int_s^(t wedge zeta^R)d_n(l,Z_l)dl dt.

The original conditional moment estimate and normalization give

    0<=E_psi<=C_T ||psi||_infinity h epsilon.          (SST10)

Let Q_psi>=0 be the sum of the conditional Dynkin/concavity slacks
multiplied by the nonnegative birth factor psi(s,X_s). This is a
well-defined nonnegative number: it can equivalently be defined
as the difference between the conditional upper bound and its
stopped endpoint before the transport factor is changed.

Integrating the age convolution over the observation time produces
F(T-s). Hence the exact UNSEEDED identity is

    int_0^T [c_psi+x_psi-rho_psi]dt
      = -int_0^T barF(T-s)rho_psi(s)ds
        +int_0^T F(T-s)J_(B,psi)(s)ds
        +E_psi+int(partial_t psi+v.grad_x psi)dM_h-Q_psi.
                                                               (SST11)

Every term has the actual law and the displayed sign. In particular,
the current in SST11 is not assumed nonpositive.

Use the actual alive seed

    c_psi^seed(t)=c_psi(t)+barF(t)rho_psi(t).

The exact SEEDED identity is consequently

    int_0^T [c_psi^seed+x_psi-rho_psi]dt
      =  int_0^T barF(t)rho_psi(t)dt
        -int_0^T barF(T-s)rho_psi(s)ds
        +int_0^T F(T-s)J_(B,psi)(s)ds
        +E_psi+int(partial_t psi+v.grad_x psi)dM_h-Q_psi.
                                                               (SST12)

These are the two age faces, the signed source face, the future
allowance, the actual transport current, and the nonnegative slack.
True exit at birth and later true exit are still on the left. There
is no independent spatial copy in this identity and no suppressed
copy-information contribution from RSC.

## 5. Consequence, native order, and the unsolved identification

The old stopped estimate gives

    sup_t rho_psi(t)<=C_T ||psi||_infinity epsilon.

Therefore the initial age face costs at most
C_T h ||psi||_infinity epsilon. Dropping the nonnegative terminal
face, exit term and slack only in the indicated upper-bound
direction, and using SST5, SST8 and SST10, proves

    int_0^T [c_psi^seed-rho_psi]dt
       <=C_T epsilon[(B^sigma+h)||psi||_infinity
                                             +h L_R(psi)]. (SST13)

For B^sigma<=h this gives

    (1/h)int_0^T [c_psi^seed-rho_psi]dt
                   <=C_T epsilon[||psi||_infinity+L_R(psi)]. (SST14)

No old fidelity error is divided by h on the right. The bound is
uniform in the possibly diverging source rate kappa_B. It is
one-sided for a signed scalar integral against a NONNEGATIVE
spacetime test; no absolute variation or decoder-error estimate
is asserted.

With a a fixed multiple of the sharp OEG gap, retain the original
order: fix b,r,B,h,R_v and the test; take the native-index limit,
then the small-exponent limit; only then vary b and the preceding
scales. For r=b^(-a0), a0>1/(2-sigma), epsilon tends to a constant
times 1/log b. For each fixed R_v the right side of SST14 therefore
tends to zero, even when h is much smaller than 1/log b.

The extra velocity stopping can be exhausted after these estimates,
using the original stable maximal tail for its population mass.
This note does NOT claim that SST14 is uniform as R_v increases:
its displayed derivative constant retains R_v. A separately
normalized decoder or current limit must retain that order and
its true exit populations.

SST pays a literal spatially tested source/transport balance for the
own concave phase observable. The unresolved step is still to
identify, or compare in the necessary signed direction, its
functional with a COMMON spatial decoder or the old/cohort Bayes
perspective. Separate upper bounds for their nonnegative errors
do not establish that signed comparison. No inter-tag common
occupation component or affine carrier follows from this identity
alone.

## 6. Orders above one: remove the extra velocity exit with a paid loss

For 1<sigma<2 the same identity can be used with the ORIGINAL
validity exit zeta_n only. Keep every definition in Sections 2--4,
but remove tau_R from it. The mass estimate |M_h|<=C_T h epsilon
uses no velocity bound and is unchanged. The actual current has
the following additional estimate when 0<epsilon<=1:

    int |v| dM_h <= C_T h epsilon^(1-1/sigma).        (SST15)

Here is the tail argument, including its source normalization.
Let M_h^0 be the positive measure SST6 with its terminal weight
R_a replaced by one. Since 0<=R_a<=1, M_h<=M_h^0. At a source
time s with postbirth age u, the original prevelocity has OEG13's
uniform stable maximal tail. The source mark has magnitude at
most B<=1. The conditional stable-upper maximal inequality for
the ACTUAL postbirth future is

    P(sup_(0<=l<=u)|V_(s+l)-V_s|>A | F_s)
                                      <=C min(1,u A^(-sigma)).

This bound, including arbitrary feedback, was reconstructed in
BST Section 2, `cohort_buffered_decoder_stable_increment_transfer.md`,
blob `ab57cf6a0a430afc4817b5553a81d58e0d007f45`. It also follows
directly by splitting the even row at A/2 and applying the
conditional martingale maximal inequality to the remaining marks.
Its constants are properties of the full stable-upper row, not
of the particular source rate kappa_B.

Normalized compensation, followed by this conditional inequality,
therefore gives, for A above the fixed initial velocity scale,

    M_h^0{|v|>A}
      <=C_T A^(-sigma) int_0^T ds int_0^(T-s)
                                               k(u)u(1+u)du
      <=C_T h A^(-sigma).                            (SST16)

Dropping true-validity restrictions only enlarges this upper
bound. It includes the full actual postbirth row, not a ballistic
or frozen-feedback substitute. There is no factor kappa_B left.

Combine SST16 with |M_h|<=C_T h epsilon. Integrating the smaller
of the two tail bounds, split at A=epsilon^(-1/sigma), enlarged
by a fixed initial-velocity constant. The low part costs at most
C h epsilon^(1-1/sigma), and the high part costs the same because
sigma>1. The bounded initial interval costs C h epsilon. This
proves SST15 and also proves absolute integrability before
removing any spatial cutoff in the current.

The original-exit version of SST12 thus has

    |int(partial_t psi+v.grad_x psi)dM_h|
      <=C_T h[epsilon||partial_t psi||_infinity
                 +epsilon^(1-1/sigma)||grad_x psi||_infinity].
                                                               (SST17)

For B^sigma<=h the same one-sided conclusion is

    (1/h)int_0^T[c_psi^seed-rho_psi]dt
      <=C_T[epsilon(||psi||_infinity+||partial_t psi||_infinity)
                 +epsilon^(1-1/sigma)||grad_x psi||_infinity].
                                                               (SST18)

This tends to zero in the native b limit for every fixed smooth
nonnegative spacetime test, independently of how small h is in
the preceding fixed-parameter diagonal. It removes the additional
velocity exit at the explicit cost of a power of epsilon. It
does not remove the original validity exit or its actual values.
For sigma<=1 the tail integral used in SST15 diverges; no such
unrestricted-velocity conclusion is claimed. The bounded-velocity
identity SST12--14 remains valid for every order.

# Joint-copy matrix kernel floors and periodic observation derivatives

Date: 2026-11-17 UTC. Author: `/root/fourier_contrast`.
Identifier: **JMK26**, version 1.
Status: complete kernel and algebraic refit estimates; independent audit
required. The periodized native ledger, counted transfer and schedule are
being developed separately by `/root/native_information`.

This supplies quantitative kernel estimates for JCF's new feature
psi(V+S_tau). It proves absolute output derivatives and a positive matrix
floor. It does NOT claim a global relative score for the unperiodized
joint copy density. Periodizing the auxiliary observation gives global
predictor control without such a claim or an extra observation mollifier.

## 1. Exact copy and matrix kernel

Fix 0<sigma<2, d>=1, m=d+sigma, 0<a<1 and a fixed A0>0.
Let S be the symmetric Levy process with complete Levy density

    rho(w)=A0 c_(d,sigma)|w|^(-m)<w>^(-m),
    W_tau=int_0^tau r dS_r,    0<tau<=1,
    a_tau=tau^(1+1/sigma).

Use JCF/TCM's normalized trigonometric feature

    psi(u)=(1,a d^(-1/2)(cos u_1,sin u_1,...))/sqrt(1+a^2),
    G(u)=psi(u)psi(u)^T,    n=2d+1.

Define the positive matrix output measure H_tau(v,dz) by

    H_tau(v,dz)=E[G(v+S_tau); W_tau in dz].               (JMK1)

Its trace is the ordinary TBC density measure k_tau(z)dz. All constants
below may depend on fixed d,sigma,a,A0, and on stated phase-box data.
None depends on an actual physical coefficient row.

## 2. Two full-support finite copy jumps give a joint lower density

Let eta(w)=C_m<w>^(-2m). There is a constant b0>0, depending only on
d,sigma, such that

    b0 A0 eta(w)<=rho(w)

for every w!=0. This follows from <w>/|w|>=1. Split off the independent
compound-Poisson component J with rate lambda_J=b0 A0 and jump density
eta. Write S=J+R for the independent residual Levy process.

In [0,tau], keep the event that J has exactly one jump at time
r in [tau/4,tau/3], one at time t in [2tau/3,3tau/4], and no others.
For their marks u,v, the joint contribution is

    s=u+v,    z=r u+t v,

with determinant (t-r)^d and inverse

    u=(t s-z)/(t-r),    v=(z-r s)/(t-r).

Here t-r is between tau/3 and tau/2. Consequently the density of this
event's joint (J_tau, int r dJ_r) measure is bounded below by

    c(A0) tau^(2-d)<s>^(-4m)<z/tau>^(-4m).              (JMK2)

Indeed each mark density is at least
c<s>^(-2m)<z/tau>^(-2m), the time rectangle has area tau^2/144,
the Jacobian contributes at least c tau^(-d), and the no-other-jump
factor is at least exp(-lambda_J). The constants include lambda_J^2.

The residual R has a uniformly positive probability, for every tau<=1,
of satisfying

    sup_(r<=tau)|R_r|<=K.

To see this directly, impose no residual jumps larger than one and use
Doob's L2 inequality on the compensated small-jump martingale; its
quadratic variation is at most C(A0) on [0,1]. Choose a fixed K large
enough. Independence of the two parts gives a positive probability.
Symmetry removes a compensating deterministic drift. Integration by
parts then gives

    |R_tau|<=K,    |int_0^tau r dR_r|<=2K tau.

Convolution with this residual event preserves the two polynomial
weights in JMK2, up to fixed constants. The COMPLETE joint copy law
therefore dominates a density

    p_tau(s,z)>=c(A0) tau^(2-d)<s>^(-4m)<z/tau>^(-4m).
                                                               (JMK3)

This is a lower absolutely continuous component of the full joint law;
no assertion that a discarded complement has zero mass is involved.

## 3. A uniform-in-v positive matrix kernel floor

Integrate JMK3 against G(v+s), with s in the full period cube
[-pi,pi]^d. The exact trigonometric average is

    int_cube G(v+s)ds
      =(2pi)^d diag(1,a^2/(2d),...,a^2/(2d))/(1+a^2),

independently of v. Thus

    BOX:
    H_tau(v,z)>=c(a,A0) tau^(2-d)<z/tau>^(-4m) I_n
                        for every v,z.                 (JMK4)

The existence of a continuous density version of H is proved next;
the positive measure inequality already proves JMK4 almost everywhere,
and continuity then proves it everywhere.

## 4. Absolute derivatives from the exact joint characteristic function

Every matrix entry of G(v+s) is a finite Fourier sum in s, with frequencies

    B contained in {0,+/-e_j,+/-2e_j,+/-e_j+/-e_k}.

For b in this finite set define the complex measure

    F_(b,tau)(dz)=E[exp(i b dot S_tau); W_tau in dz].

Its exact Fourier transform, with the plus-sign convention, is

    Fhat_(b,tau)(xi)
      =exp(int_0^tau Psi(b+r xi)dr),
    Psi(zeta)=int(cos(zeta dot w)-1)rho(w)dw.            (JMK5)

The stable lower bound on rho for |w|<=1 gives

    -Psi(zeta)>=c A0|zeta|^sigma-C A0.

Also, by the elementary two-term power inequality,

    int_0^tau |b+r xi|^sigma dr
       >=c_sigma tau^(1+sigma)|xi|^sigma-C_sigma tau|b|^sigma.

Consequently, uniformly over the finite set B and tau<=1,

    |Fhat_(b,tau)(xi)|
       <=C(A0) exp[-c A0 a_tau^sigma |xi|^sigma].        (JMK6)

Fourier inversion now proves that each F_(b,tau) has a bounded smooth
density, and, for every integer j>=0,

    sup_(v,z)||D_z^j H_tau(v,z)||
       <=C_j(A0,a) a_tau^(-d-j).                        (JMK7)

Indeed the relevant integral is int |xi|^j exp(-c A0 a_tau^sigma
|xi|^sigma)dxi. The finite Fourier coefficients of G are bounded
uniformly in v. This proves existence, continuity and all absolute
derivative bounds without a relative derivative assertion.

## 5. A global matrix floor from one actual phase box

Let mu be a probability law on (x,v) with

    mu({|x|<=R0, |v|<=R0})>=p0>0.                       (JMK8)

Its joint-copy matrix output is

    M(y)=int H_tau(v,y-x-tau v)mu(dx,dv).

Put

    b_*=4m+2-d.

On the phase box, <(y-x-tau v)/tau><=C_(R0) tau^(-1)<y>.
JMK4 therefore gives

    M(y)>=c_(p0,R0,a,A0) tau^(b_*)<y>^(-4m) I_n.        (JMK9)

For a finite law, replace p0 by its UNNORMALIZED box mass; the estimate
is homogeneous. It does not normalize a small color fiber. Total-color
M is enough to control a symmetric predictor.

Convolving with the fixed observation J_delta from JCF, for any
0<delta<=1, preserves JMK9 with a uniform constant: integrate the
convolution over |u|<=1, whose J_delta mass is bounded below. The
absolute derivative bounds JMK7 are also preserved. Thus JMK9 is
compatible with JCF's regularized construction.

## 6. Periodic observation and derivative bounds uniform in its size

Now record only O=(X+tau V+W_tau) modulo 2R Z^d, with R>=1 fixed
through the tau interval. The ACTUAL physical law and copy are unchanged.
Only the auxiliary observation is coarsened. Let H_tau^R be the
periodization of H_tau in its output coordinate.

The Fourier series on the torus has coefficients

    (2R)^(-d) Hhat_tau(v,pi k/R),    k in Z^d.

JMK6 implies absolute convergence of the series with every number of
derivatives. Since R/a_tau>=1,

    R^(-d) sum_k (|k|/R)^j exp[-c(a_tau|k|/R)^sigma]
         <=C_j a_tau^(-d-j).                            (JMK10)

This is the usual lattice shell estimate; the sum is bounded by
C(R/a_tau)^(d+j), cancelling its prefactor. For j=0 the zero mode
contributes R^(-d)<=a_tau^(-d). Thus the absolute derivative bound
JMK7 holds for H_tau^R UNIFORMLY R>=1.

For y in the central cube [-R,R]^d, keep the unperiodized summand in
the lower bound JMK9. The resulting periodic matrix density satisfies

    BOX:
    M^R(y)>=c tau^(b_*)<R>^(-4m) I_n
                    for EVERY torus point y.            (JMK11)

The same positive phase-box assumption JMK8 is the only law premise.
The lower bound is global on the torus; no new matrix-kernel relative
score is required. JCF's covariant shifts and source eta-reweighting
continue to hold with output shifts interpreted modulo 2R Z^d.

## 7. Explicit global periodic Sylvester refits

Assume JMK8 for a normalized current law. For any bounded scalar
F in [0,1], form C_F=E[F G(V+S_tau); O in dy] on this torus and solve

    M W_F+W_F M=2C_F,    W_F=W_F^T,    0<=W_F<=I.

For F=U and F=I, put E=W_U-W_I and

    epsilon=E_mu|U-I|.

Independence of the copy from the actual scalar U-I and JMK7 give

    ||D^j(C_U-C_I)||_infinity<=C epsilon tau^(-kappa_j),
    ||D^j M||_infinity<=C tau^(-kappa_j),
    kappa_j=(1+1/sigma)(d+j).                            (JMK12)

Here the color I and U remain on the SAME actual law. No product
receiver energy or normalized rare color appears.

Let

    u0=b_*+kappa_0,
    u1=2b_*+kappa_0+kappa_1,
    u2=3b_*+kappa_0+2kappa_1.

The inverse of H->MH+HM has operator norm at most 1/(2 lambda_min M).
Differentiate ME+EM=2(C_U-C_I) once and twice in a fixed basis.
Using JMK11--12 successively gives

    ||E||_infinity<=C epsilon tau^(-u0)<R>^(4m),
    ||DE||_infinity<=C epsilon tau^(-u1)<R>^(8m),
    ||D^2E||_infinity<=C epsilon tau^(-u2)<R>^(12m).
                                                               (JMK13)

For the second derivative, the possible exponent
2b_*+kappa_0+kappa_2 is dominated by u2 because
u2-(2b_*+kappa_0+kappa_2)=b_*+kappa_0>0. The remaining terms are
smaller as well. Thus these displayed, deliberately nonoptimal powers
cover every term. There is also the universal bound ||E||<=1.

Let Delta_w E=T_w^T E(y+tau w)T_w-E(y). For |w|<=1,

    ||Delta_w E||<=C |w| (||E||+tau||DE||),

while for all w it is at most 2||E||. The actual natural row has a
uniform small-mark second moment and a uniform COMPLETE large-mark
rate. Therefore the FULL refit energy has the algebraic bound

    E_(mu,copy) int Q|Delta_w E Psi|^2nu(dw)
       <=C epsilon^2 tau^(-2u1)<R>^(16m).               (JMK14)

There is no incoming-receiver or output-tail localization in this
inequality: periodic global derivatives control the small marks and
the full rate controls all large marks. When integrating the genuine
native fibers, epsilon^2<=epsilon is available. The actual counted
budget and source/age integration are obligations of the separate
native transfer, not conclusions about an arbitrary mu.

## 8. Quantified loss from periodizing the auxiliary observation

For the same latent feature and scalar reward F in [0,1], let V_fine
be the optimized risk from the real-valued observation Y and V_R the
optimized risk from Y modulo 2R Z^d. Then

    0<=V_R-V_fine<=P(Y notin [-R,R)^d).                  (JMK15)

The lower bound is conditional-information monotonicity. For the upper
bound, use the fine optimal predictor on the central cube and extend
it periodically as a competitor. It agrees with the fine predictor
on that cube, and every squared loss is at most one elsewhere. This
argument applies to the symmetric matrix risk and to scalar Brier
risk, including the live harmonic reward. It does not assert equality
of fine and periodic output laws.

If the actual output has a fixed p-th moment, JMK15 costs at most
C R^(-p). Such a moment must be supplied on the actual current/birth
law in the native application. The separate native proof must choose
R, copy floors and recent width in an admissible order. No unrestricted
communication conclusion is drawn here.

## 9. Sources and division of work

- JCF26 v1, `fourier_joint_copy_velocity_frame_and_covariant_absorption.md`,
  `64d15cf226b12ea10331715bfab5b208c74e2a50`, specifies the new joint frame.
- TBC, `../../2026-11-10-transport/notes/tempered_ballistic_copy_scores_and_conditional_native_ledger.md`,
  `f23d3bc7796fb18dc49b423d1a43ad40fd456cfc`, specifies the exact copy and
  its scalar density. The joint floor above is proved here.
- SMB26, `d90b6f4e2c44ac36c162b1fb3c7a360c02d1bb42`, supplies the symmetric
  predictor and bounded-loss stationarity. NLA supplies the actual
  natural-row moment/rate bounds when the native law is used.

The periodized-observation proposal was made by native_information
while deriving the augmented CMH transfer. The explicit two-jump floor,
finite-frequency derivative calculation, lattice bound and displayed
Sylvester exponents were independently derived here. Native source
accounting and the final parameter schedule remain in that companion.

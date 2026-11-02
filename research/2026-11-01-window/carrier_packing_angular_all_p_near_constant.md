# One fixed near-constant row class has every crossing exponent p>1

Date: 2026-11-02. Authors: `/root/carrier_packing` and `/root`.
Root supplied the Dawson comparison in AAP2 and the centered second
convolution in AAP7; carrier_packing supplied the beta-mixture extension
and uniform small-exponent perturbation.
Status: complete candidate; independent audit requested. This is an
actual-law crossing theorem, not a solution of the source gate.

## AAP1. Statement and exact row scope

Fix 0<sigma<2 and a fixed amplitude a_0>0. Normalize the symmetric
stable generator L_sigma to have Fourier multiplier -|xi|^sigma,
and write its Levy density as j_sigma(w)=c_sigma|w|^(-1-sigma).
There exists epsilon_0>0 such that EVERY actual predictable even row

    K_t(w)=a_0 j_sigma(w)+R_t(w),
    |R_t(w)|<=epsilon_0 j_sigma(w),
    epsilon_0<a_0,                                    (AAP1)

has the BPT conditional crossing and buffered bounded-velocity
time-tube estimates for EVERY exponent p>1. The same epsilon_0 works
for all these p; the estimate constants may depend on p and diverge
as p decreases to 1. The statement also holds with AAP1 imposed only
for |w|<=r_* and an arbitrary even globally stable-bounded row outside,
with a constant horizon error as in ACB/BPT.

For independent pair paths one applies the statement to the summed
row; the base amplitude and perturbation bounds both double, so the
relative smallness condition is preserved. Full predictable time,
state, mark, and history dependence of R is allowed.

The base amplitude is ONE FIXED number. A broad predictable scalar
amplitude interval is not silently included: unlike ACB's critical
positive Gaussian source, the logarithmic source used below changes
sign, so one transport scale need not work for arbitrary amplitude
ratios. The exponent p=1 is also excluded.

## AAP2. A Dawson comparison with a self-contained sign proof

Put

    D(z)=exp(-z^2/2) integral_0^z exp(s^2/2)ds,
    A_2(z)=1-zD(z),
    H(z)=(z-1)[1-(z-1)D(z)].

Thus D is odd and solves D'+zD=1. We first prove

    A_2(z)+H(z)=z-(z^2-z+1)D(z)>=0,                 (AAP2)

with equality only at z=0. Let r(z)=z/(z^2-z+1) and F=r-D. Direct
differentiation gives

    F'+zF=z(z-1)(z-2)/(z^2-z+1)^2,     F(0)=0.

For z<0, integrating from 0 backwards makes F positive. On (0,1),
the right side is positive. On (1,2), exp(z^2/2)F decreases, so it
suffices to check F(2)>0. For z>2 it increases again. The required
value is D(2)<2/3, equivalent to

    exp(2)>3 integral_0^1 exp(2u^2)du.

Expand both exponentials. The difference is
sum_(n>=0) (2^n/n!)[1-3/(2n+1)]. Its n=0 term is -2, its n=1 term
is zero, and all later terms are positive. Through n=4 its sum is

    -2+4/5+16/21+4/9=2/315>0.

This proves AAP2 on the whole line.

Choose kappa<1 sufficiently close to 1. Then

    A_2(z)+kappa H(z)>0             for every z.       (AAP3)

Indeed where H<0 the perturbation improves AAP2, including near its
only zero. On the set H>0, the ratio (A_2+H)/H is strictly positive,
has limit one at both infinities, and stays away from zero on the
remaining compact set. A sufficiently small decrease of kappa
therefore preserves positivity. The left side tends to kappa at
infinity, so it has a strictly positive global minimum.

## AAP3. A minimum comparison stable under every spatial contraction

The positive Dawson axis has a useful single-minimum structure. Write

    A_2'(z)=(z^2-1)D(z)-z.

It is negative on (0,1]. At any positive zero above 1, its derivative
is 2/(z^2-1)>0. Its large-z expansion is 2/z^3+O(z^-5), so it has
exactly one positive zero z_m, the unique positive minimum of A_2.
The preceding D(2)<2/3 shows z_m>2. The large-z expansion follows
directly from the Dawson integral or its first-order ODE, with the
usual integral remainder.

Moreover

    H'(z)=(z-2)A_2'(z).

Thus H is nondecreasing on [z_m,infinity). For z>=0 and 0<=t<=1,
if z<=z_m then A_2(tz)>=A_2(z). If z>=z_m then
A_2(tz)>=A_2(z_m) and H(z)>=H(z_m). In either case AAP3 gives
a UNIFORM positive lower bound

    A_2(tz)+kappa H(z)>=c_*>0.                        (AAP4)

For negative z the conclusion only improves. To see this, compare
D(z) for z>0 with z/(1+z^2). The difference solves a first-order
equation with positive forcing 2z^2/(1+z^2)^2 and zero initial value,
so D(z)>z/(1+z^2). Hence

    H(-z)-H(z)=2[(z^2+1)D(z)-z]>0.

A_2 is even, proving AAP4 on the entire real line. The uniform c_*
can be the minimum of AAP3 on [0,z_m], since the comparison beyond
z_m uses its value at z_m.

## AAP4. A beta mixture transfers the sign to every stable order

Let g=P log|.|, where P is standard Gaussian convolution, and put

    A_sigma(z)=L_sigma g(z)
       =integral_0^infinity exp(-xi^2/2)
                          cos(xi z)xi^(sigma-1)dxi,
    C_sigma=2^(sigma/2-1)Gamma(sigma/2).

The logarithmic generator formula also follows as the q->0 limit of
the absolutely justified cosine representation in AAP5 below.
For 0<sigma<2 let T have the beta distribution with parameters
(sigma/2,1-sigma/2). Then

    A_sigma(z)=C_sigma E[A_2(z sqrt(T))].              (AAP5)

For a direct proof, expand the cosine integral into its entire power
series. Gaussian integrability justifies termwise integration, and
the coefficients give

    A_sigma(z)/C_sigma
      =sum_(n>=0) (sigma/2)_n/(1/2)_n
                            (-z^2/2)^n/n!.

The same series for A_2 has numerator (1)_n. Beta moments
E T^n=(sigma/2)_n/(1)_n prove AAP5, with absolute convergence on
compact z sets. The identity A_2=1-zD also follows by a single
integration by parts in its cosine integral.

Averaging AAP4 now proves the globally strict inequality

    A_sigma(z)+kappa C_sigma H(z)>=C_sigma c_*>0.    (AAP6)

This extends the local second-order Dawson sign argument to every
0<sigma<2. The centered two-stage regularization in AAP7 pays all
these orders without requiring a classical second Y derivative before
the final smoothing.

## AAP5. Uniform passage from the logarithm to all small q>0

Set k=1+sigma, a=1, and use the angular profiles

    E_q(u)=P(|.|^q)(u+1),
    O_q(u)=P(sgn(.)|.|^q)(u+1),
    T_qF=(u/k)[qF-uF'],
    b=k a_0 kappa C_sigma.

Fix a sufficiently small q_max<min(1,sigma). On compact u sets,
(E_q-1)/q converges in C2 to g(u+1). This follows by differentiating
the Gaussian kernel and using the integrable bound
|(|y|^q-1)/q|<=|log|y||max(1,|y|^q_max).
Therefore

    [a_0 L_sigma E_q+b T_qE_q]/q
       ->a_0[A_sigma(u+1)+kappa C_sigma H(u+1)].      (AAP7)

The generator passage is also explicit. In
|y|^q=c_q integral_0^infinity(1-cos(xi y))xi^(-1-q)dxi,
one has c_q/q->1; integration by parts gives
c_q/q=[Gamma(1-q)cos(pi q/2)]^(-1). Thus

    L_sigma E_q(u)/q
      =(c_q/q)integral_0^infinity exp(-xi^2/2)
                          cos(xi(u+1))xi^(sigma-q-1)dxi.

The convergence is dominated on compact u sets. Uniformly for small q,
this signed integral is O((1+|u|)^(q-sigma)). To verify the tail bound,
put nu=sigma-q in a compact subset of (0,2), split the integral at
xi=1/|u+1|, and integrate by parts on the remainder. One integration
suffices when nu<1; two give the bound when nu>1, exactly as in GPC5.
At sigma<=1 choose q_max<sigma/2, so nu<1; at sigma>1 choose also
q_max<sigma-1, so nu>1. The constants are uniform in these ranges.

Gaussian Taylor expansion, retaining the factor q in the remainders,
also gives uniformly for small q

    T_q E_q(u)/q=(1/k)|u|^q+O(|u|^(q-1))

at both infinities. Consequently the favorable transport dominates
the signed generator outside one fixed compact interval, uniformly
in q. Inside that interval AAP6--7 give a positive margin. Hence
there exist q_0>0 and c>0 such that

    a_0 L_sigma E_q+b T_q E_q
                    >=c q(1+|u|)^q,  0<q<=q_0.       (AAP8)

## AAP6. One perturbation window works for all these q

The needed absolute curvature bound is especially simple and does
not require a uniform power expansion at infinity. The Gaussian
cosine representation and absolute Fubini give

    sup_u integral |delta_w^2 E_q(u)|j_sigma(w)dw
       <=C c_q integral_0^infinity exp(-xi^2/2)
                                      xi^(sigma-q-1)dxi
       <=C q.                                         (AAP9)

The sine representation of the odd power has coefficient
d_q=[integral_0^infinity sin(x) x^(-1-q)dx]^(-1), which tends to
2/pi and stays bounded as q->0. The same argument gives

    sup_u integral |delta_w^2 O_q(u)|j_sigma(w)dw<=C.

The odd angular transport satisfies
|T_q O_q(u)|<=C(1+|u|)^q uniformly for 0<q<=q_0. On compact sets
this follows from smooth Gaussian convolution and its uniformly
bounded first derivative. At large u the power expansion supplies
O(q|u|^q), with the additional Gaussian tail uniformly bounded.

Choose epsilon_0>0 small enough in AAP1, independently of q, so that
its perturbation in AAP9 costs at most half of AAP8. Then

    L_K E_q+b T_qE_q>=(c/2)q(1+|u|)^q,
    |L_K O_q+b T_qO_q|<=C(1+|u|)^q.

Taking M_q>=1+C'/q gives F_q=M_q E_q+O_q>=0 and

    L_KF_q+b T_qF_q>=0

for every row in the SAME class AAP1 and every 0<q<=q_0. Constants
in the potential may grow as q->0; the row window does not shrink.

## AAP7. Lift, actual-law transfer, and limits of the result

Use exactly ACB's kinetic lift

    U_q(D,Y)=(b|D|)^(q/k)
       F_q(sgn(D)Y/(b|D|)^(1/k)),       D!=0.

Its interface transport measure is 2delta_0(D)|Y|^(q+1). Rescaling
and reflection preserve AAP1. The transport remainder and the absolute
jump integral are locally integrable in D, with powers bounded by
r^(-sigma)|Y|^q+r^(q-sigma) and r^(q-sigma), respectively. The relevant
D exponents -sigma/k and (q-sigma)/k are greater than -1 at EVERY
stable order. Thus the distributional inequality can first be
convolved with the one-sided smooth eta_delta in D, holding the
current row fixed. Denote the result U_delta.

A second derivative in Y after this first smoothing need not exist
at small sigma. The following centered second convolution repairs
this without changing the actual row. The original U_q is uniformly
q-Holder in Y, with constant C_q independent of D; scaling cancels
the Holder factor. Consequently

    [partial_D U_delta(D,.)]_(C^q)
                           <=C_q ||eta_delta'||_1<=C_q/delta.

Convolve U_delta in Y with a centered, nonnegative, smooth compact
probability rho_epsilon. The generator commutes with this TEST
translation when the actual row K(w) is held fixed. Its absolute
Fubini is paid by the D-integrable bound just stated. The only
transport commutator is

    integral z rho_epsilon(z)
       [partial_D U_delta(D,Y-z)-partial_D U_delta(D,Y)]dz,

whose absolute value is at most C_q epsilon^(1+q)/delta. The centering
of rho is essential for subtracting the second term. Therefore the
fully smooth test obeys

    (Y partial_D+L_K)U_(delta,epsilon)
      >=2 eta_delta(D)(|.|^(1+q)*rho_epsilon)(Y)
                         -C_q epsilon^(1+q)/delta-C_tail.  (AAP10)

The tail constant is zero for global AAP1 and finite for its local
small-mark version. This use of a Y convolution is legal because
the inequality before convolution holds for EVERY row in the class;
the coefficient itself is never translated or averaged.

Apply stopped Ito to this smooth nonnegative test. Its endpoint growth
is bounded by C_q(1+|Y|^q+|D|^(q/k)), uniformly for delta,epsilon<=1.
Choose q<q'<sigma to pay endpoint uniform integrability and remove
localization. Now let epsilon tend to zero FIRST at fixed delta.
The commutator vanishes, and Fatou gives the desired nonnegative tube
term. Only then let delta tend to zero and use the outgoing-visit
argument. No C2 limit in Y is asserted or needed.

The constant-error large-mark argument, one-sided initial visits,
and buffered first-hit/PTC time bound proceed as in ACB/BPT. They
prove every exponent 1+q with 0<q<=q_0; bounded-velocity comparison
supplies every larger p. This completes AAP1 for ALL stable orders,
with its single fixed row window. PPT's explicit small-sigma contrast
window is a separate, potentially wider quantitative proper class.

## AAP8. Constant tracking gives a logarithmic endpoint weakening

The preceding proof also gives a quantitative bound on its cost as
q decreases to zero. Choose M_q between C_1/q and C_2/q. The Gaussian
power bounds and the kinetic lift then give endpoint growth with
constant C/q. Fix one q'<sigma and reduce q_0<q' if necessary; all
q moments of the endpoints are bounded by 1 plus that fixed q' moment.
The large-mark error is likewise at most C/q, since its q-Holder
constant is O(1/q) and sigma-q stays bounded away from zero. The
two-stage smoothing error disappears before the trace estimate is
taken. Thus the conditional visit bound and BPT time-tube bound can
be chosen as C/q, with C independent of 0<q<=q_0.

For any eta>0, integrate these nonnegative tube estimates against
q^eta dq over (0,q_0). The cost is finite because
integral_0^q_0 q^(eta-1)dq<infinity. On any bounded velocity patch,

    |Y| integral_0^q_0 q^eta |Y|^q dq
       is comparable to
       |Y|/[log(e+1/|Y|)]^(1+eta).                    (AAP11)

For small |Y|, substitute v=q log(1/|Y|); away from zero both weights
are comparable positive continuous functions. Hence the logarithmic
weight on the right of AAP11 has the same finite conditional tube
potential and buffered |I|^beta bound. The corresponding visit weight
is [log(e+1/|Y|)]^(-1-eta). In particular the expected number of
bounded-velocity right visits with Y>=r is O(log(1/r)^(1+eta)) for
small r, with the analogous buffered first-hit bound.

On a compact graph piece with velocity modulus omega, the quadratic
trace restricted to BOTH incoming particles is now bounded by

    C omega(delta)[log(e+1/omega(delta))]^(1+eta)
                                                |I|^beta ->0.

The case eta=0 and a uniform conditional p=1 estimate from the joint
origin are not claimed. The later BLT note pays the ordinary buffered
p=1 estimate by retaining and renormalizing the initial potential.
None of these conclusions supplies source domination of mixed
graph/complement traces, arbitrary ellipticity contrast, or the
unrestricted Holder target.

## AAP9. The relative row window can be universal in the stable order

The preceding proof can be tracked to choose one numerical theta_*>0
such that epsilon_0=theta_* a_0 is admissible for EVERY 0<sigma<2.
Only q_0 and the estimate constants may then depend on sigma. This
does not assert any uniform endpoint estimate as sigma tends to 0
or 2.

Indeed kappa and c_* in AAP3--4 are numerical constants, independent
of sigma. The zero-exponent margin is a_0 C_sigma c_*. For fixed sigma
choose the tail cutoff R used in AAP5. Reduce q_0 further so that
(1+R)^q_0<=2. Compact convergence and the uniform favorable tail then
give, with a numerical c_1>0 depending only on kappa,c_*,

    a_0 L_sigma E_q+bT_qE_q
              >=c_1 a_0 C_sigma q(1+|u|)^q,
                            0<q<=q_0(sigma).

For the perturbation, AAP6's absolute-Fubini bound is a fixed numerical
multiple of c_q C_(sigma-q), where
C_nu=integral_0^infinity exp(-xi^2/2)xi^(nu-1)dxi.
Shrink q_0(sigma) so that c_q/q<=2 and
C_(sigma-q)/C_sigma<=2. Its absolute curvature is therefore at most
C_1 C_sigma q with a numerical C_1. Choosing
theta_*<min(1/2,c_1/(2C_1)) pays the perturbation at every order.
The odd-profile multiplier M_q may depend on sigma, but it is chosen
after this even-profile positivity and does not shrink the row window.

Thus sufficiently small UNIVERSAL relative deviation from a fixed
normalized stable row pays AAP's all-p>1 result, and consequently the
later buffered p=1 and actual rank-BV results in BLT. The fixed-amplitude
and ordinary-source-buffer qualifications remain unchanged.

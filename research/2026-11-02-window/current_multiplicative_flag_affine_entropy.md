# Multiplicative count weights give a scalar affine entropy comparison

Date: 2026-11-02. Proposed by /root; reconstructed and developed by
/root/signed_current. Status: new actual auxiliary-weight construction and
exact scalar identities; independent audit requested. The original physical
process and all its future rows remain unchanged.

## MCG1. Change the auxiliary weights, not the physical dynamics

Keep one actual finite A category with deterministic intensity lambda>0
and compact even mark probability Gamma(dw). Its physical jump is part
of the original row, as in RSG/PRV. Let N=N_A and choose

    G_t=2^(N_t),       b_r=Delta G_r=G_(r-)

at every actual A event. All births are retained. For any normalized
nonnegative age kernel k,

    Z_k(s)=sum_(r<=s) b_r k(s-r),
    sum_(r<=s)b_r=G_s-1,
    Z_k(s)<=k(0)G_s                                 (MCG1)

when k is nonincreasing. Unlike the original bounded flag, G is not
bounded pathwise. Its moments are nevertheless explicit:

    E G_t^p=exp(lambda t(2^p-1))<infinity             (MCG2)

for every finite p>0. In particular the finite weighted source has
total mass E(G_T-1), and old mass is exp(lambda t). In the inherited
bounded-jump/finite-upper-q setting, Holder and the actual velocity
moments pay every fixed weighted velocity moment needed by the
chronology. This assertion does not import nonexistent high moments
for an unrestricted stable tail.

The whole old and receiving measures now are

    m_t=E[G_t delta_(Z_t)],
    S(dt,dx,dv')=lambda dt E[G_t delta_(X_t)(dx)
                           integral Gamma(dw)delta_(V_t+w)(dv')]. (MCG3)

The old receiving source is +S. The exponential recent source is
+S/h and its death is -n_h/h. The same actual source appears in both
equations. Its scalar predictable rate is lambda G_(t-), which is
unbounded; bounded-source-rate martingale estimates are not invoked.

At an A event G_post=2G_pre. Thus the incoming/outgoing old weights
retain the fixed factor-two moderation used by the state estimates.
At every other event the flag has no jump. Compact-mark rational
moderation gives S_R<=C_R m_R, preserved by every later common
observation. The physical cap h n_h<=m and its terminal conditional
version are still exact.

The original ordinary law and this weighted law have the same null
sets on finite time/phase strips: G is finite and strictly positive
almost surely, with finite expectation. Hence an inherited compact
hyperplane carrier E remains an old hyperplane carrier. If it had
positive original flag-source mass, it has positive MCG3 source mass.
WSA2--3's argument then applies verbatim: on-E births have transverse
marks almost surely, off-E births start a positive distance away,
and source/age Fubini uses sum b<=G. Finite weighted source mass
permits dominated convergence. Thus n_h(E) tends to zero, its narrow
limit is the same postbirth S with S(E)>0, and the fixed-R entropy
diverges as h decreases to zero. No quantitative escape rate or
uniform-in-R TSE source estimate is claimed.

## MCG2. Exact future count expectations under the full retained clock

The actual A count retains its intensity lambda under the full B
time/q clock C. Conditional compensation of dG=G_- dN gives

    E[G_(s+u)|H_s^C]=exp(lambda u)G_s.              (MCG4)

For exponential k_h, eta=exp(-l/h), the terminal Doob weights are

    alpha_s^(s+l)=exp(lambda l)G_s,
    beta_s^(s+l)=eta Z_h(s)+c_h(l)G_s,
    c_h(l)=lambda[exp(lambda l)-exp(-l/h)]/(1+lambda h). (MCG5)

This follows by compensating the true future births and integrating
lambda G_s exp(lambda u) k_h(l-u) over 0<u<l. All future physical
dependence has disappeared from this SCALAR count expectation. It
has not disappeared from the actual phase law.

These weights are functions of the current original/A history and l,
so their phase prior is independent of the future B clock. REST/B
future-value jumps and the bare incoming Palm-prior response vanish,
as in WSA. The actual future Gaussian-response equality is exact.
No independent replacement of a physical continuation is used.

After any common observation the terminal pair is therefore

    mD=exp(lambda l)m,       nD=eta n+c_h(l)m.

Let

    rho=exp(-(1/h+lambda)l),
    kappa=lambda/(1+lambda h).

Its ratio is the scalar affine contraction

    rD=rho r+kappa(1-rho),       r=n/m.             (MCG6)

There is no second flag-density ratio to control.

## MCG3. Exact convex entropy lost by the affine contraction

For 0<rho<=1 define the centered function

 Phi_(rho,kappa)(r)
   =psi(r)-rho^(-1)psi(kappa+rho(r-kappa))
                          +(rho^(-1)-1)psi(kappa). (MCG7)

It satisfies Phi(kappa)=Phi'(kappa)=0 and

 Phi''(r)=(1-rho)(1+kappa)
           /[(1+r)(1+rho r+kappa(1-rho))]>=0.       (MCG8)

Thus Phi is a nonnegative convex entropy. Write H_Phi=integral mPhi(r),
M=mass(m), F0=F_psi(m,n) and FD=F_psi(mD,nD). The exact identity is

 FD=eta[F0-H_Phi]
                   +[exp(lambda l)-eta]psi(kappa)M. (MCG9)

The last term is linear in the old measure. Every common probability
observation preserves its mass. Consequently for ANY common observation
channel T,

    L_T FD=eta[L_T F0-L_T H_Phi]<=eta L_T F0.        (MCG10)

This is a genuine scalar-affine entropy identity, not an assumed
contraction of a pre-existing heat loss by a second observation.
The positive common heat losses obey the same formula. In particular
the adverse terminal heat difference is nonpositive:

    LtD-eta Lt0=-eta Lt_Phi<=0.                    (MCG11)

The current-v heat difference has the same sign, so its opposite
sign in the transfer must still be paid. Fixed rational-v scores
and MCG8 pay it by a mass constant, with the small factor 1-rho
on bounded lag/h intervals.

## MCG4. Exact current identities, including the indefinite shear

At a fixed current pair and fixed lag, transport currents are linear
in the entropy function. The linear mass term in MCG9 has zero
relative current. Therefore BOTH the Student component and the
complete physical current satisfy the exact identities

    PD_Student=eta[P0_Student-P_Phi,Student],
    PD_physical=eta[P0_physical-P_Phi,physical].     (MCG12)

Here P_Phi is the actual current for the physical pair (m,n) tested
with the convex entropy Phi. These are equalities, not inequalities
obtained by contracting a positive Fisher form with an indefinite
covariance direction. In particular P_Phi,Student has no sign from
the convexity of Phi alone.

The physical pair's Phi source/death term is exactly

 B_Phi=(1/h)integral S Phi'(r)
         -(1/h)integral n Phi'(r)
                  +integral S[Phi(r)-rPhi'(r)].     (MCG13)

Thus along a fixed lag, where rho,kappa are constant under simultaneous
time shift,

 d_s H_Phi=P_Phi,Student+C_Phi+Lv_Phi-Lt_Phi+B_Phi,
 P_Phi,physical=d_s H_Phi-C_Phi-B_Phi.              (MCG14)

Both physical-time endpoints are retained. The source S is the true
receiving measure in MCG3; it has not been replaced by lambda m.

## MCG5. A sharper small-lag physical transfer

Suppose 0<h<=1 and 0<l<=c h for fixed c. Put z=(1/h+lambda)l,
so rho=exp(-z) stays bounded away from zero. Directly from MCG7--8,

 |Phi'(r)|<=C z,
 0<=Phi(r)<=C z(r+kappa),
 r Phi''(r)+r^2|Phi'''(r)|<=C z.                   (MCG15)

For example Phi'(r)=log[(1+r)/(1+rho r+kappa(1-rho))]
lies between -log[1+kappa(1-rho)] and -log rho. The second derivative
formula proves the other displayed derivative bounds.

Because S<=C_Rm and old/recent masses are bounded on the fixed horizon,
MCG13 gives integral |B_Phi|<=C_R z/h. The same rational derivative
and moderation proof used in RCC gives integral |C_Phi|<=C_R z:
the recent test has its first two v derivatives bounded by C_R z,
and the old test's corresponding derivatives are bounded by C_R z r,
which integrates against m to the recent mass. Pairing the even rows
and the finite moderated second mark moment completes the estimate.
The endpoints in MCG14 are bounded by C z using MCG15.

Consequently

    |integral P_Phi,physical|<=C_R z/h,
 |integral[PD_physical-eta P0_physical]|
                        <=C_R z/h<=C_R l/h^2.      (MCG16)

Constants are uniform in positive spatial base blur. This genuinely
tends to zero with l at fixed h, rather than merely staying O(1/h).

For the Student component, MCG12 and the exact Gaussian-response
identity give

 PD_Student-eta P0_Student
       =-eta[P_Phi,physical+Lt_Phi-Lv_Phi].         (MCG17)

Since Lt_Phi>=0 and the vertical loss is O_R(z), the SIGNED upper
transfer obeys

    integral[PD_Student-eta P0_Student]<=C_R l/h^2.  (MCG18)

The reverse inequality at an individual lag still contains Lt_Phi.
It is not removed by convexity; it is the positive term in that
orientation.

## MCG6. The remaining heat correction has an explicit lag-face formula

At fixed physical s, both the Gaussian observation and the function
Phi_l change with lag. Differentiating its scalar parameter gives

 partial_l Phi_l(r)
   =[(1/h+lambda)/rho] D_psi(kappa || kappa+rho(r-kappa))>=0. (MCG19)

The Bregman orientation in MCG19 is essential. Explicitly its
numerator is

 D_psi(kappa||u)=u-(1+kappa)log(1+u)+psi(kappa).

Hence the exact terminal derivative is

 partial_l H_Phi_l(s,s+l)
       =integral m_l partial_l Phi_l(r_l)-Lt_Phi_l. (MCG20)

For l in [ell,2ell] with 2ell<=c h, the first term is at most C/h
by its displayed formula and bounded masses. The entropy faces are
O(ell/h) by MCG15. Therefore

    integral_ell^(2ell) Lt_Phi_l dl<=C ell/h.        (MCG21)

A normalized strip average gives C/h and pays the reverse Student
transfer, independently of a full-Gram inverse estimate. The two
lag endpoints and the positive scalar-parameter derivative have
both been retained; no moving parameter was differentiated as if
it were fixed.

## MCG7. The exact obstruction that remains

The affine formula simplifies every future-source response and
provides a useful convex remainder. It does not bound either
individual fine physical Student current. Combining MCG9 and MCG12,

 integral[PD_physical-FD/h]
 =eta integral[P0_physical-F0/h]
       -eta integral[P_Phi,physical-H_Phi/h]
       -[exp(lambda l)-eta]psi(kappa)integral M/h.  (MCG22)

The last two terms are paid by the bounds above. The SAME eta
multiplies the leading physical current and entropy. Thus the
critical coefficient is again one. A vanishing lag at fixed h
recovers the fine pair; a long lag can smooth its observation but
then does not by itself control the fine current after division
by eta. The auxiliary-weight change is valid and useful, but no
target solution or strict fine entropy contraction is claimed.

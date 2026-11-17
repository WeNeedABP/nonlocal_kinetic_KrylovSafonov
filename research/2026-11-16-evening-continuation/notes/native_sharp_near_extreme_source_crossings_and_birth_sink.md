# Sharp near-extreme source crossings with compact senders and full receivers

Date: 2026-11-17 UTC. Author: `/root/native_information`.
Identifier: **SXC26**, version 2.
Status: complete localized sharp-source estimate; independent audit requested.
The unlocalized classical outside-sender trace remains OPEN.

The exact same-time sharp modulus pays an instantaneous physical crossing
quantity under a genuine product source, if the two levels approach the
bits slowly. It is instantaneous in SOURCE AGE and integrated over
PHYSICAL TIME; no fixed-physical-time estimate is claimed. The sender is localized to a polynomial compact phase box;
EVERY receiving mark is retained. The original full classical source
cannot be treated as globally sharp outside its approximation box.
An explicit rejected-birth sink records any use of the localized result
in a recent population. No small tail mass is multiplied by an infinite
small-mark rate.

## 1. Exact sharp modulus and classical limit order

Use the SAME STF/STE ancient sharp profile and its CPB classical
recovery W_j. With the forward reflected convention
U_alpha(t,x,v)=u_alpha(-t,-x,v), STF5.1 gives EXACTLY

    |U_alpha(t,x,v+w)-U_alpha(t,x,v)|<=|w|^alpha       (SXC1)

at every same-time phase point. The coefficient is one. This is
the sharp SAME-TIME statement; no nonsharp temporal coefficient
has been inserted.

At each fixed alpha and prescribed finite physical horizon, CPB
gives uniform convergence W_j->U_alpha on growing phase boxes.
For any finite R_alpha, however large as a function of alpha,
first take j large enough that

    {|x|<=R_alpha, |v|<=R_alpha+1}
        lies in the approximation box,
    sup on that box |W_j-U_alpha|<=e_j,  e_j<=a_alpha/4.
                                                               (SXC2)

Thus, for senders in K_(R_alpha)={|x|,|v|<=R_alpha} and |w|<1,

    |W_j(t,x,v+w)-W_j(t,x,v)|<=|w|^alpha+2e_j.         (SXC3)

This is an ABSOLUTE approximation error. There is no coefficient
1+C alpha log R_alpha in SXC3. Polynomially growing R_alpha is
allowed because the classical limit is taken at FIXED alpha before
alpha decreases. No uniform rate of classical convergence in alpha
is asserted.

## 2. Slowly shrinking levels and an excluded mark radius

Fix A>0 structurally and set, for sufficiently small alpha,

    L_alpha=log(1/alpha),
    a_alpha=A alpha L_alpha<1/8,
    b_alpha=1-a_alpha,
    r_alpha=alpha^(4A)=exp(-4a_alpha/alpha).            (SXC4)

Let f_j=clip_[0,1] W_j. Define the unoriented separated crossing

    J_alpha(v,v')
       =1_{ f_j(v)<=a_alpha, f_j(v')>=b_alpha }
          +1_{ f_j(v')<=a_alpha, f_j(v)>=b_alpha }.     (SXC5)

The two events are disjoint. On either event the RAW W_j values
differ by at least 1-2a_alpha. For small a_alpha,

    r_alpha^alpha=exp(-4a_alpha)<=1-3a_alpha.

Combining SXC2--3 gives a strictly smaller bound than 1-2a_alpha
when |w|<r_alpha. Therefore, for every compact sender,

    J_alpha(v,v+w)=0       if |w|<r_alpha.             (SXC6)

This conclusion uses no transport derivative and no fresh quadratic
energy. Receiving values outside the growing classical box are not
used in SXC6, because its marks are smaller than one. They remain
present in the next step.

## 3. Exact full-tail source crossing bound

Keep NLA's SAME ordinary parents mu_i, immutable bit i, and literal
source B_i=m_i tensor eta. Its natural row is
Q=q_s g(v+w)/g(v), eta=c_eta g^2. For fixed bit i write
e_i(v)=|f_j(t,x,v)-i|. The crossing event satisfies pointwise

    J_alpha(v,v')<=[e_i(v)+e_i(v')]/(1-a_alpha).        (SXC7)

Indeed at least one endpoint is within a_alpha of the opposite bit.
Use SXC6 only at the compact sender, then enlarge the remaining
nonnegative sender integral to the FULL eta source. WMC7's exact
receiving-tail exchange yields

    int dt sum_i int m_i(dx) int eta(v)1_(K_R)
        int Q(t,x,v,w)J_alpha(v,v+w)nu(dw)dv
       <=C r_alpha^(-sigma)
             int dt sum_i int m_i(dx) int eta(v)e_i(v)dv
       <=C alpha^(-4A sigma)[C alpha+o_j(1)].          (SXC8)

Every |w|>=r_alpha, including arbitrarily large receivers and
receivers outside the approximation box, is included. The identity
eta(v)Q(v,w)=c_eta q_s(v,w)g(v)g(v+w), followed by the Student
convolution bound, is the reason no receiver cutoff is necessary.

The same bound holds if the integrand is multiplied by any loss
between zero and one, including |Delta f_j|^2 on the crossing
event. It does not bound Gamma(f_j,f_j) away from this event.

In particular choose A=1/(16sigma). Then

    r_alpha=alpha^(1/(4sigma)),     4A sigma=1/4,
    limsup_(j->infinity) [localized crossing trace]
                                      <=C alpha^(3/4).  (SXC9)

Any fixed 0<A<1/(4sigma) gives a positive power in SXC8.

## 4. Near-bit coverage and its different rate

The SAME source fidelity gives

    int_B 1_{ I=0, f_j>a_alpha
                      or I=1, f_j<b_alpha }
       <= [C alpha+o_j(1)]/a_alpha
       <= C/[A log(1/alpha)]+o_j(1).                 (SXC10)

Thus the near-extreme bands cover asymptotically all of the true
colored source. This rate is LOGARITHMIC, not alpha^(3/4).
If a later argument multiplies SXC10 by h^(-1) or by a rapidly
growing observation weight, that exact factor remains. A polynomial
h=alpha^b does not by itself pay h^(-1)/log(1/alpha).

By contrast, an actual source ledger factor h^(-1) multiplying
the crossing trace SXC8 is paid whenever

    h=alpha^b,       b<1-4A sigma,                    (SXC11)

before any further displayed observation amplification is included.
These two error types must not be conflated.

## 5. Exact rejected-birth sink, if localization is used dynamically

The theorem SXC8 estimates only compact SENDERS. It does not estimate
the classical crossing trace from K_R^c. The fact that B(K_R^c)
is small does not bound its possible small-mark crossing intensity.

One legal auxiliary population may reject births outside K_R and
otherwise run the unchanged full actual law. The ordinary parents
mu_i and their full source B_i are NOT altered. With the HVR
relaxation clock h, its exact equation is

    partial_t nu_i^R
       =A_Q^*nu_i^R+h^(-1)(B_i-nu_i^R)-E_i^birth,
    E_i^birth=h^(-1)1_(K_R^c)B_i dt.                 (SXC12)

If the seed is also rejected outside K_R, its removed initial measure
must be retained separately. The sink is at age zero, at the actual
receiving phase. There is NO subsequent killing merely because a
descendant leaves K_R; every later jump and natural drift continues.

For any fixed 0<beta<min(1,sigma), NLA's actual source moments give

    sup_t B_i(t,K_R^c)<=C R^(-beta),
    ||E_i^birth||_TV<=C h^(-1) R^(-beta),             (SXC13)

and the initial rejected mass has the same R^(-beta) bound. The
natural conservative propagation and the exponential renewal kernel
give pointwise and integrated removed population mass <=C R^(-beta).
For bounded loss tests the source-sink ledger error is precisely
the displayed O(h^(-1)R^(-beta)).

Set R_alpha=alpha^(-D). For h=alpha^b, the birth sink tends to zero
if D beta>b. If current test/refit bounds add a factor
alpha^(-K rho), the actual requirement is D beta>b+K rho.
For several finite polynomial factors add all their exponents.
This is compatible with SXC2: increasing D changes the required
classical approximation box but does NOT worsen the coefficient
or the mark exponent in SXC3--4.

The accepted source 1_(K_R)B_i is NOT a literal full product source.
Any current-product calculation must retain E_i^birth or a proved
bounded-loss/refit error. It is invalid to drop the sink and then
apply a theorem requiring the unchanged product eta. Likewise no
lower stable row for a surviving killed process is asserted; the
full row appears only through the full-generator-plus-sink equation.

## 6. Provenance and actual remaining scope

The logarithmic use of sharpness is inherited. The complete sources
read for this calculation are:

- STF, research/legacy-root/notes/2026-10-27a/
  same_time_sharp_failure_profiles_20261027a.md,
  13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43, especially the exact
  coefficient-one modulus STF5.1 and the fixed-alpha limit order.
- CPB, 9c264371414cff9e6206dfe9c9abb6c36147c00d: classical growing
  boxes and local uniform recovery of that same sharp field.
- SCL, research/2026-10-28-window/
  sharp_profile_conditional_logarithmic_separation.md,
  766c76142ace8a00585203303dc942847864ab49: earlier all-subcoupling
  sharp logarithmic budget and conditional trace limitations.
- The other SCL, research/2026-11-04-window/
  core_sharp_confinement_logarithmic_separation.md,
  a2c9f6ebbe18ccb00371ececc97d555bc5a2a7ac: sharp classical diagonal,
  active confinement and the same logarithmic separation tradeoff.
- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9, and WMC26 v1,
  0f49016f992df19e9c2fb30a751ba2455959d3b1: genuine ordinary source,
  native fidelity and full natural receiving-tail exchange.
- CLF26 v2 and JKS26 retain the actual receiving-sink chronology.

The specific scoped conclusion here is a quantitative instantaneous
crossing trace on compact born senders at slowly shrinking near-bit
levels, with full receivers. It neither estimates the omitted
outside-sender trace nor proves spatial overlap or a favorable OPJ
source sign. The root pointed out the classical exterior issue and
required the explicit sink and derivative schedule above.

This note was created remotely after the local execution server
became unavailable. Its GitHub blob is intended for the parent-owned
research publication; this author does not update branches.

Version 2 preserves v1 and makes explicit that the fresh trace is at
source age zero but integrated in physical time, exactly as in NLA9.
No estimate is changed.

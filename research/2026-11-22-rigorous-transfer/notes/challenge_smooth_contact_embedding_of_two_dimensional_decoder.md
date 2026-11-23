# Smooth genuine contacts can carry the two-dimensional decoder

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **SCE35-challenge**.
Status: **written auxiliary countertest; independent audit requested**.

The two-dimensional decoder in SJD35 can be perturbed into a law using
genuine smooth quadratic contact resets. The same actual-law curvature,
material-action, jump-energy, small reset-variance, and maximal-tag
resources can still vanish. Consequently a communication theorem that
uses only those resource estimates and contact geometry would require
an additional hypothesis.

This is **not a target PDE counterexample**. Neither the global original
native source inequality nor the normalized global sharp modulus/barrier
origin is asserted. In particular, small source action integrated along
these particular paths is not a pointwise source bound on the original
domain. Those are substantive exclusions, not approximation errors.

## 1. Audited decoder input and robust margins

Use SJD35,
`communication_two_dimensional_single_jump_decoder.md`, exact
`21d4b5d5544e53241a024fea876662a9eb2d7ad1`, with its independent audit
`audits/contact_audit_two_dimensional_single_jump_decoder.md`, exact
`6c1de7da67f4a037b1104309b9db1ceda34ffc70`.
Fix d=2, 0<sigma<1/1000, a constant stable reference intensity c_ref>0,
and a fixed sufficiently large velocity source bound R. As in SJD set

    Delta=1/N,       r=Delta,       L=Delta r,
    a_0=(0,0),      a_1=(1/2,sqrt(2)/4).

Its smooth decoder g_N takes values in [-1,1] and equals the own sign
s_i on the high-probability path event. Use chi=(1+g_N)/2, so chi=1 on
the colour-0 plateau and chi=0 on the colour-1 plateau. In constructing
its smooth cutoffs, reserve an extra fixed multiple of rho=Delta^200
between the good inner path tubes and the edge of each plateau. SJD's
estimates already allow these fixed tube-factor enlargements; none of
its exponents changes.

We need its following explicit robust consequence. Until the fixed
velocity exit, an external forecast path and any phase path differing
from it by at most C Delta eta in x and C eta in v have the same own
plateau, provided eta/r=o(rho). At a mesh time the prospective forecast
receivers, with all coordinate rounding choices, are on the own
forecast plane. They also lie in the own plateau, with the same margin,
on the good event. To check the latter assertion, the own P^+ plane is
independent of the integer rounding choice. A competing opposite P^-
plane depends only on x; its exclusion is precisely the boundary
exception in SJD section 5. The other opposite P^+ plane is separated
by the offset. Own-plane priority suppresses the lower-priority sheets.
All reset receivers from |v|_infty<=R lie in |v|_infty<R+1 for large N.

Use the SJD construction with the slightly larger comparison bound R+1.
Then a perturbed path may stop at its own actual R exit without requiring
the external comparison path to have stopped at the same time. Its full
large exit receiver is covered by the robust exterior spatial decoder
in SJD section 6. The probability of failure of these robust statements
is at most

    epsilon_N<=C Delta^(1-500sigma).                   (S1)

The other displayed SJD powers are larger. Constants here and below may
depend on the fixed sigma, R, and intensities.

For definiteness choose

    eta=Delta^1000,
    q_0=Delta^(1/8),       q_f=Delta^(1/16),
    q(t)=q_0 exp(l t),     l=(1/16)log(1/Delta),
    alpha=Delta^(1/4),    c_prod=exp(-1/2).             (S2)

Thus q_f=alpha^(1/4), q_0=alpha^(1/2), and the logarithmic schedule has
the same legal exponent relation r_*+c_log=1/2<1 as in CMC. The contact
kernel built below is independent of q, so these choices cause no
selection circularity.

## 2. An exact smooth parabolic contact cap

In one velocity coordinate let psi_0 be the r-periodic continuous
function

    psi_0(s)=s(r-s)/2,       0<=s<=r.

Convolve periodically with a nonnegative even smooth unit-mass mollifier
supported in (-eta,eta), obtaining psi. Distributionally

    psi_0''=-1+r sum_(k in Z) delta_(kr),
    psi''=-1+r sum_(k in Z) mollifier_eta(s-kr)>=-1.   (S3)

Moreover psi''=-1 whenever dist(s,rZ)>eta,
0<=psi<=r^2/8, and |psi'|<=r/2. These statements are independent of
the possibly very small mollifier width.

At mesh time t_j define

    B_i(t_j,x,v)=1-q(t_j) sum_(m=1)^2
                           psi(v_m+x_m/Delta-r a_(i,m)). (S4)

Then H_i^B(v)=q(t_j)|v|^2/2-B_i(t_j,x,v) is globally smooth and convex.
It is affine in each coordinate on every shrunken lattice gap. Write
the corresponding velocity lattice in one coordinate as b_k=r(k+a)-x/Delta.
For a source v_m:

* if |v_m-b_k|<=eta for some k, keep that coordinate fixed;
* if b_k+eta<v_m<b_(k+1)-eta, round it barycentrically to
  b_k+eta and b_(k+1)-eta.

Use independent coordinate randomizers. Every coordinate output differs
by at most eta from one of the literal lattice points b_k. Its conditional
mean is the sender coordinate, and its variance is at most r^2/4.
The tensor receiver law lies in one affine face of H_i^B, allowing
degenerate faces for the fixed coordinates. Consequently

    E[B_i(u)-B_i(v)]=(q/2)E|u-v|^2.                 (S5)

This is an exact smooth contact construction, not the invalid claim that
a smooth function has the nonsmooth cap's isolated corner contacts.
The small contact bands are what reconcile smoothness with the adjacent
affine faces.

### Smooth physical-time extension

For cell j use the ballistic first integral

    zeta_(j,i)(t,x,v)=[x+(t_(j+1)-t)v]/Delta-r a_i.

It satisfies Y zeta_(j,i)=0, where Y=partial_t+v.grad_x.
Choose a smooth time partition theta_j such that theta_j=1 at t_j and
on most of its cell. Blend from the preceding cell to j in a window
immediately BEFORE t_j of width at most Delta/10. At most two terms
are active, their velocity multipliers have absolute value at most two,
and integral sum_j |theta_j'|dt<=C N. Define globally

    B_i(t,x,v)=1-q(t) sum_j theta_j(t)
                                  sum_m psi(zeta_(j,i,m)). (S6)

The mesh values remain exactly S4. The functions are smooth, and

    1-C q r^2<=B_i<=1,
    |grad_v B_i|<=C q r,
    integral_0^1 sup_(x,v)|YB_i|/q dt<=C r^2(l+N).   (S7)

The derivative estimate follows from Y zeta=0, differentiation of q,
and the total variation of the time partition. The windows need not be
chosen independently of the finite decoder; their widths do not appear
in the integrated bound.

For 0<sigma<1, bounded amplitude and the global Lipschitz bound give

    integral |B_i(v+w)-B_i(v)| nu(dw)<=C q r^(2-sigma),
    P_(B_i)+N_(B_i)<=C q r^(2-sigma),
    Gamma_(c_ref)(B_i)<=C q^2 r^(4-sigma).           (S8)

Indeed split |w| at r, use C q r |w| on the inner region and C q r^2
on the outer region. The constants do not depend on eta. No receiving
tail or smoothing-scale remainder is omitted. The first estimate is
why this particular cap argument uses sigma<1.

## 3. Exact complementary fields and genuine original contacts

For large N, B_0B_1>=c_prod. Set on the entire receiving space

    G_0=(c_prod/B_1)^(1-chi) B_0^chi,
    G_1=c_prod/G_0.                                  (S9)

Both fields are smooth and bounded between c_prod and 1. Their product
is exactly c_prod. Moreover

    G_i<=B_i globally,
    G_0=B_0 on chi=1,       G_1=B_1 on chi=0.         (S10)

Fix a mesh sender in the interior of its own plateau, and require that
all the finitely many prospective S5 receivers also lie in that own
plateau. At the sender and these receivers, q|v|^2/2-G_i equals H_i^B;
globally it is at least H_i^B. A supporting plane of the affine face of
H_i^B is therefore a global lower support for q|v|^2/2-G_i, with equality
at the sender and receivers. Hence the explicit S5 law is a GENUINE
quadratic contact kernel of the original smooth G_i, and

    W_i=0,
    E[G_i(after)-G_i(before)]=(q/2)E|Delta V|^2.      (S11)

This verifies the full global contact statement, not merely contact
with a locally modified field. Finite scalar contact selection outside
these guarded sources can be declared arbitrarily; it is never used.

Define one common algorithm as follows. Its live class is the current
open own plateau of chi. At mesh times use the explicit own S5 kernel
if the sender and every prospective receiver pass the plateau guard;
otherwise stop at the actual sender without a reset. Between mesh
times retain the constant c_ref stable motion. Stop on a continuous
plateau departure or a stable jump to a different class/gray region,
using the common source-receiver class rule of CKR. Retain all actual
receiving values. Physical source/time exits take precedence. There is
no stored initial colour; each class index is a function of the current
phase. A reset causing physical exit is sampled in full and counted.

The additional plateau/guard stop will have vanishing probability. It
is included explicitly because equality in S10, not merely proximity
to it, is used to prove S11.

## 4. Coupling to the literal decoder: errors do not accumulate in phase

First keep the offset fixed externally and couple the new band-rounding
law to the SJD literal lattice law. Give them the same stable noise.
Use maximal or quantile coupling of the coordinate grid-index choices.
Associate each band receiver with its nearby lattice point, writing

    Y'_j=L(n_j+a)+Delta e_j,       |e_j|_infty<=eta,

when its grid index agrees with the literal forecast Y_j=L(n_j+a).
This includes fixed coordinates inside a contact band.

As long as all previous grid indices agree, the exact forecast recursion
implies at the next mesh time

    X'_(t_(j+1))-X_(t_(j+1))=Delta e_j,
    V'_(t_j)-V_(t_j)=-e_(j-1)+e_j.                  (S12)

The initial errors are zero. Thus throughout each intervening cell the
errors are bounded by C Delta eta in position and C eta in velocity.
The next forecasts differ by at most C Delta eta. Literal barycentric
grid-index probabilities are Lipschitz in the normalized forecast,
and shrinking each gap by eta changes those probabilities by at most
C eta/r. The same estimate holds in a contact band, where the new law
uses its nearest grid index deterministically. Therefore the conditional
chance of an index mismatch at a given mesh time is at most C eta/r.
In d=2 the coordinate union only changes the constant, so

    P(any index mismatch)<=C N eta/r=C Delta^998.    (S13)

No derivative of the decoder or unproved long-time stability estimate
has been used. In particular the displacement is not N times the
one-step displacement: the forecast identity S12 removes that false
accumulation.

Since eta/r=Delta^999=o(rho), the robust SJD event and S12 keep every
source and prospective receiver in its own guarded plateau. The new
externally indexed law and the common law consequently agree up to
the first guard/class failure. Their full stopped-path mismatch or
additional-stop probability is at most

    e_N=C[Delta^(1-500sigma)+Delta^998].             (S14)

The larger comparison box from section 1 handles different physical
exit times, and the full exterior decoder handles the actual stable
exit receiver. The good event still has its correct field value there.

Every performed reset has conditional mean zero and total variance at
most d r^2/4. Therefore, globally on the stopped common law,

    E sum |Delta V|^2<=C N r^2=C Delta,
    E sup_t |reset martingale|^2<=C Delta.           (S15)

There is no uncontrolled rare continuation branch. The constant stable
driver cancels in the same-stop comparison with the untouched reference;
only the sampled reset increments enter this second-moment estimate.

## 5. Full weighted curvature and material resources on the actual law

Consider cohort i until its declared common stop tau. At each live
source Gi=Bi. Put

    ell_i=B_i-G_i>=0,
    D_i=c_ref integral ell_i(t,x,v+w)nu(dw).          (S16)

The integrand vanishes locally at each live source, so this full receiving
integral is legal. The exact identities and inequalities are

    (Y+L_(c_ref))G_i=(Y+L_(c_ref))B_i-D_i,
    P_i<=P_(B_i),          N_i<=N_(B_i)+D_i/c_ref.   (S17)

These compare the actual global fields at the actual source and retain
every receiver. With delta_i=1-G_i, normalized stopped Dynkin and S11 give

    E int_0^tau D_i/q dt
      =E[delta_i(tau)/q(tau)]-delta_i(0)/q_0
          +E int_0^tau (Y+L_(c_ref))B_i/q dt
          +l E int_0^tau delta_i/q dt
          +(1/2)E sum |Delta V|^2.                  (S18)

Before stopping, delta_i<=C q r^2. At the terminal receiver the same
bound holds on the good event, whereas 0<=delta_i<=1 always. Thus

    E[delta_i(tau)/q(tau)]<=C r^2+e_N/q_0.

Combining S7, S8, S15 and S18 proves

    E int D_i/q <= C R_N,
    R_N=r^2(1+l+N)+r^(2-sigma)+e_N/q_0 ->0.         (S19)

In the chosen parameters it is bounded by a constant times

    Delta+Delta^(2-sigma)+Delta^2 log(1/Delta)
                                  +Delta^(7/8-500sigma).

The smallest displayed exponent is strictly positive for sigma<1/1000.
Consequently

    E int (P_i+N_i)/q <=C R_N,
    E int |YG_i|/q <=C r^2(l+N),
    E int |(Y+L_k)G_i|/q <=C R_N                    (S20)

for any fixed constant original row k>c_ref. This last row may be chosen
in any fixed stable-comparability interval containing it.

The full original jump energy is also paid. Since Gi=Bi at the source
and ell_i>=0, boundedness gives

    Gamma_k(G_i)<=2 Gamma_k(B_i)+C D_i.

Together with S8 and S19 this proves

    E int Gamma_k(G_i)/q <=C R_N.                   (S21)

At every performed contact reset both endpoints are in the own plateau,
so |Delta G_i|<=C q r^2 and

    E sum |Delta G_i|^2/q<=C q_f N r^4 ->0.         (S22)

The expected contact gaps W_i vanish exactly. Equations S15 and S19--22
are estimates on this ENTIRE declared common stopped law. They are not
expectations transferred across a rare classifier-error continuation.

For the common maximum M=max(G0,G1), live sources have M=Gi. Its stable
receiving switch gap is paid by D_i: whenever the opposite field exceeds
Gi, one has Gi<=sqrt(c_prod), whereas Bi>=1-Cq_fr^2. Thus the difference
M-Gi at that receiver is at most a fixed constant times Bi-Gi. The full
curvature, jump energy and absolute material bounds for M follow as well.
There are no surviving opposite-majority resets, and their possible
class-changing stable jumps are included at the declared true class stop.

## 6. Native-looking exponential features and strong retention

On the good path Gi=Bi=1-O(q_fr^2) uniformly, including the actual physical
exit. Hence its maximal own deficit and the common ratio
g=G0/(G0+G1) retain their respective distinct fixed tags, up to errors
O(q_fr^2) and an exceptional probability at most e_N. The product is
exactly exp(-1/2) on the full receiving space.

Set F_i=-2 log(G_i)/alpha. Then F_i>=0, G_i=exp(-alpha F_i/2), and
alpha(F0+F1)=1 identically. For every fixed 1<=p<2,

    E sup_(t<=tau) F_i^p
       <=C[(q_f r^2/alpha)^p+e_N alpha^(-p)] ->0.    (S23)

Thus even the unscaled own-height moments can be small in this example.
The exponential birth remainder is bounded by C Gamma_k(G_i), because
c_prod<=Gi<=1, so its full weighted occupation also vanishes. The exact
logarithmic chain and S20--21 give

    E int |alpha(Y+L_k)F_i|/q <=C R_N.

In fact the unweighted expected absolute original height source tends
to zero as well, since (q_f/alpha)R_N->0 with S2. None of these integrated
claims implies a uniform pointwise upper bound on (Y+L_k)F_i.

## 7. Spatial separation survives, including fixed initial displacement

S12 changes positions by O(Delta eta), which is much smaller than SJD's
ordinary-time spatial tube widths and their separation. Its same-clock
spatial purity argument therefore applies to the contact-band laws,
with the additional e_N deletion. The two live spatial occupation
measures have quadratic overlap tending to zero and masses bounded below
by a fixed positive constant. S15 supplies the same-reference comparison
used for that survival estimate.

The initial points may remain (0,0) and (L a_1,0), as in SJD. Alternatively,
translate the entire second cohort by the integer spatial lattice vector
L(N^2,0)=(1,0). All fields, caps, decoder tests and reset kernels are
periodic in x with period L. The same proof then starts from positions
0 and (1,0)+L a_1, whose separation tends to one. Increasing the fixed
source box by a constant preserves its true-exit accounting. The ordinary
constant stable reference laws still have overlapping positive-time
spatial distributions, while the contact laws remain separated by the
common fine code.

## 8. What this countertest does and does not settle

The exact flat-plateau objection in SJD section 10 is correct: a genuine
contact reset from Gi=1 has zero variance. SCE replaces that exact value
by a smooth deficit O(qr^2), whose favorable contact gain pays the small
variance. This is why the new construction is compatible with S11.

The result rules out obtaining uniform same-clock spatial communication
from the displayed actual-law resource package, genuine smooth velocity
contacts, positive constant stable motion, and vanishing additional exit
mass alone. It does not contradict RSC or CMC: their original global
native PDE/source hypotheses are absent here. Our fields are designed
around the code, and no original equation with a uniformly small bounded
source is proved at the unused off-plateau phases. The native normalized
global sharp modulus and its exact barrier construction have likewise
not been verified. Any proof exploiting those stronger global inputs
remains open to this test.

The next mathematical action is therefore to identify a consequence of
the full original PDE or sharp modulus that is not exhausted by S15 and
S19--23. Merely adding genuine contacts or unscaled own-height moments
to the generic communication hypothesis is insufficient for the
construction above.

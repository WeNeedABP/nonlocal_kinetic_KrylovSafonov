# Compact velocity weights with the exact full native risk current

Date: 2026-11-17 UTC. Author: /root/challenge_geometry.
Identifier: **CVW26**, version 1, frozen for independent audit.
Status: complete auxiliary localization statement. The actual law, native
field, literal source, and full jump tails are retained. No communication
or Holder conclusion is asserted.

## 1. Statement and conventions

Fix d>=1, 0<sigma<2 and 0<lambda<=Lambda. The original even row q(w)
lies in [lambda,Lambda], nu(dw)=|w|^(-d-sigma)dw, and

    L_q f(v)=(1/2)int q(w)[f(v+w)+f(v-w)-2f(v)]nu(dw).

Use the same Student ground g(v)=c<v>^(-d-sigma) and the complete
natural generator

    L_Q f=g^(-1)L_q(gf)-f g^(-1)L_qg,
    Q(v,w)=q(w)g(v+w)/g(v).

The canonical compensated interpretation is used when needed; the
quadratic product identities below use the complete jump measure.
All constants may depend on a fixed radius R>=1.

There exist smooth compact weights h_n, n sufficiently large, such that

    0<=h_n<=1,  supp h_n subset B_(R+1),
    inf_(B_(R/2)) h_n >=c_R>0,
    L_Q h_n >=-C_R h_n,       Gamma_Q h_n<=C_R,       (CVW1)

pointwise for EVERY original row, uniformly in n and in the departure
time and position. No bound on derivatives of q is used. In addition,

    h_n(v) -> h(v)=(1-|v|^2/R^2)_+^p                 (CVW2)

for one structural p in (sigma/2,sigma), and

    1-h_n(v)<=C_p min(|v|^2/R^2,1)+C_R/n.           (CVW3)

The nonsmooth limit need not be inserted into a martingale formula:
each application below uses one fixed smooth h_n, with uniform constants.

## 2. A compact universal original-row barrier

Put psi(v)=g(v)(1-|v|^2/R^2)_+^p and let delta=R-|v| inside the
boundary collar. Choose p from a fixed interval [p_0,sigma), where

    sigma/2<p_0<sigma,       p_0>sigma-1.

The second condition follows already from the first because sigma<2.
Avoid p=1 if convenient; it is not needed.

For sufficiently small delta, the distance power and its amplitude obey

    c delta^p<=psi(v)<=C delta^p,
    |D^2 psi(z)|<=C delta^(p-2) when |z-v|<=delta/2, (CVW4)

uniformly in p in [p_0,sigma). Constants include the fixed compact g
ratios and the radius R. Consequently the ENTIRE negative paired
increment has the bound

    int [psi(v+w)+psi(v-w)-2psi(v)]_- nu(dw)
                                          <=C delta^(p-sigma). (CVW5)

Indeed marks below delta/2 use CVW4 and int_0^(delta/2) r^(1-sigma)dr.
Every remaining mark has negative part at most 2psi(v), whose tail
integral is C delta^(-sigma). This argument includes all large marks.

Choose a fixed inward cone and a fixed small r_0>0. If w belongs to
that cone and K delta<=|w|<=r_0, then v+w is inside the ball at
distance at least c|w| from the boundary, while v-w lies outside.
A sufficiently large fixed K, uniform in p>=p_0, gives

    psi(v+w)+psi(v-w)-2psi(v)>=c |w|^p.

Thus the positive paired mass is at least

    c int_(K delta)^(r_0) r^(p-sigma-1)dr
     =c[(K delta)^(p-sigma)-r_0^(p-sigma)]/(sigma-p). (CVW6)

Let M^- be the original even stable extremal operator, with positive
second increments charged to lambda and negative ones to Lambda.
Choose p<sigma so close to sigma that the coefficient

    c lambda K^(p-sigma)/(sigma-p)-C Lambda

is strictly positive. After this p is fixed, choose a sufficiently
thin fixed collar. CVW5--6 then show M^-psi>=0 there. At points
outside the ball, psi=0 and every receiving value is nonnegative,
so the same inequality holds (possibly as +infinity exactly on the
boundary). On the remaining interior compact set psi has a positive
minimum, its local second derivatives are bounded, and the outgoing
tail is finite. Therefore

    M^-psi>=-C_R psi on all space.                       (CVW7)

The positive collar singularity is locally integrable: p-sigma>-1.
For absolute Fubini in the next step one can use the direct boundary
layer estimate

    ||delta_w^2 psi||_(L1)<=C_alpha |w|^alpha, |w|<=1,

for any sigma<alpha<min(2,p+1). The strip of width O(|w|) costs
O(|w|^(p+1)); its complement uses second derivatives and gives
O(|w|^min(2,p+1)), with a harmless logarithm at p=1. The mark tail
is integrable because psi is compactly supported.

## 3. Smooth weights and the ground transform

Let zeta_n be a nonnegative smooth approximate identity supported
in B_(1/n), and psi_n=psi*zeta_n. For each fixed even multiplier a(w),
hold that SAME multiplier while convolving. Fubini and CVW7 give

    L_a psi_n(v)
       =int zeta_n(y)L_a psi(v-y)dy
       >=int zeta_n(y)M^-psi(v-y)dy
       >=-C_R psi_n(v).                                  (CVW8)

This is also the usual concavity/positive-convolution inequality for
M^-. It translates the TEST, never the original state-dependent row.

Since |grad log g|<=C_g, psi_n<=exp(C_g/n)g. Set

    h_n=exp(-C_g/n)psi_n/g.

Then 0<=h_n<=1, its support is in B_(R+1/n), and CVW2--3 and the
compact lower bound follow from the approximate identity and the
relative first derivative bound on g. The bound |L_qg/g|<=C_g from
the full Student-ground construction and CVW8 imply the first
generator inequality in CVW1.

The functions h_n have a uniform global C^alpha modulus for some
alpha>sigma/2, with alpha<=1. Take alpha=p if p<1, and alpha=1 if
p>1. On a fixed compact departure set, small marks therefore give
an integrable bound C|w|^(2alpha) for Gamma_Q h_n. Large marks are
finite by compact support and the full natural kernel. At departures
outside a larger fixed velocity ball h_n(v)=0, and only marks landing
in B_(R+1) contribute. For such receiving u,

    g(u)/g(v) |u-v|^(-d-sigma)<=C_R g(u)

when |v| is large. Their integral is uniformly finite. This proves
Gamma_Q h_n<=C_R on ALL velocities, retaining every receiving tail.

The pointwise lower generator estimate is uniform for the original
full rows. It does not assert a uniform upper bound on L_Q h_n as
n grows, nor any ellipticity of a killed or censored process.

## 4. Exact same-law weighted risk

Fix one h=h_n. Keep the SAME ordinary actual natural law and the
SAME bounded pre-reward future-harmonic field 0<=U<=1:

    (partial_t+v dot grad_x+L_Q)U=0.

Let Y=X+independent spatial noise with fixed kernel K. It may be the
Student kernel of width epsilon, or that kernel convolved with a
Gaussian of covariance a Id. Define

    m_h(y)=E[h(V)K(y-X)],   u_h(y)=E[h(V)U K(y-X)]/m_h(y),
    R_h=E[h(V)(U-u_h(Y))^2],
    vbar_h=E_h[V|Y],      d_h=Cov_h(U,V|Y).

All conditional quantities use the h-weighted actual measure, without
normalizing its total mass to one. Put e=U-u_h(Y). The physical
risk derivative splits into transport and collision. Its reverse
transport current is

    T_h=2 int m_h d_h dot grad_y u_h.                    (CVW9)

Its EXACT reverse collision current is

    C_h=-E[e^2 L_Qh]
        -2 E[e Gamma_Q(h,U)]
        -E int Q(v,w)h(v+w)|Delta_w U|^2 nu(dw).        (CVW10)

The final term is RECEIVER weighted. Replacing it by h(v)Gamma_QU
would omit int Q Delta h |Delta U|^2. Formula CVW10 follows directly
from

    L_Q(h e^2)-2h e L_QU
      =e^2 L_Qh+2e Gamma_Q(h,U)
                         +int Q h(v+w)|Delta U|^2 nu.

This identity keeps the same observed value y through a physical
velocity jump. Since |e|<=1, CVW1 and Cauchy--Schwarz give

    BOX:
    C_h<=C_R R_h+C_R sqrt(W_U)
             -E int Q h(v+w)|Delta_wU|^2 nu(dw),       (CVW11)

where W_U=E Gamma_QU is the ACTUAL ordinary work. For a finite
population of mass M the middle term is C_R sqrt(M W_U).
For a time strip J this integrates to C_R sqrt(M |J| int_J W_U).

No fresh product-receiver Gamma U is used. At a fixed smooth native
stage every formula is legal by the standard actual backward
construction and localization. The inequality is uniform in n,
the native index and the spatial noise width. Passing to a limit
may use the inequality directly; no singular boundary trace of the
limit weight is assumed.

## 5. Linear localized pressure and exact heat geometry

Because h is supported in B_(R+1), both V and vbar_h lie there.
For the Gaussian variance a (heat generator (1/2)Delta_y),

    partial_a R_h=F_h=int m_h |grad_y u_h|^2>=0,
    M_h=E[h(V)(U-u_h(Y))^2 |V-vbar_h(Y)|^2]
                                           <=4(R+1)^2 R_h.

Consequently

    BOX:
    |T_h|<=2 sqrt(M_h F_h)
                 <=4(R+1)sqrt(R_h F_h).                 (CVW12)

This needs NO velocity moment assumption. It is an actual linear
pressure-risk bound for this localized risk, not a bound on HPG's
unweighted affine pressure. With the Student relative score one
also gets |T_h|<=C_R epsilon^(-1)R_h directly.

The physical clock and the observation-noise clock remain different.
A chosen physical Gaussian variance a(t) contributes a'(t)F_h to
the forward risk derivative. CVW12 does not by itself convert a
coarse-to-fine observation schedule into a favorable sign.

## 6. Fidelity, coarse faces, and the literal source

For the same actual prior and labels U,I in [0,1],

    |sqrt(R_h(U))-sqrt(R_h(I))|<=sqrt(E h|U-I|^2).

This is Hilbert projection contraction in the weighted measure.
Also, writing r_X for the unweighted raw-X risk,

    0<=r_X(I)-R_h(I)<=E(1-h).                            (CVW13)

To prove the upper difference, test r_X with the weighted optimal
u_h in [0,1]. For any k in (0,2] with a uniform actual k moment,
CVW3 gives

    E(1-h_n)<=C R^(-k)E|V|^k+C_R/n.                    (CVW14)

Thus an ALREADY established positive raw-X coarse face can be
retained by first choosing R large, then n large. A fine face
transfers since R_h<=r_X. This does not manufacture an unproved
raw-X coarse face from a different focal observation.

For an actual product birth B=mu_(I,X) tensor eta, the weighted
incoming measure is EXACTLY

    h B=mu_(I,X) tensor [h(v)eta(v)dv].                  (CVW15)

Let c_h=int h eta>0. For the immutable bit I,

    R_h(B,I)=c_h r_X(mu,I),

and its incoming posterior equals the original parent's raw-X
posterior. For a recent population nu with literal source
kappa(B-nu), the exact reverse source current is

    S_h=kappa[R_h(nu,I)-R_h(B,I)-J_h],
    J_h=int m_(hB)|u_(hB)-u_(hnu)|^2>=0.               (CVW16)

For the live U the same formula uses its actual source values and
posteriors, with the genuine source fidelity when replacing them
by I. This is NOT the self-source formula for Pi(h nu). The parent
in B remains the original ordinary population, and no original
birth coordinate or time is resampled.

Equations CVW11--16 supply compact velocity pressure without losing
the actual full row. They do not give a sign to the remaining
ordinary-parent/recent source comparison or to a decreasing-noise
schedule. Those remain exact target-facing obligations.

## 7. Provenance and scope

Read in full or in the precise load-bearing sections before freezing:

- SPH v2, notes/native_sublinear_halfline_barriers_and_true_anchor_weights.md,
  blob f81c1d2cecdb74193a22df62931ed8ff5a2f624f, already proves lower
  half-line power barriers, same-row ground conjugation, and native
  weighted collision bounds. The positive-crossing/negative-part
  architecture and the importance of the literal weight are inherited.
- DKB, research/2026-10-30-window/cutoff_direct_smooth_kinetic_barrier.md,
  blob 8ebfb29d8ad5a8b1cdbb0e65760c3f3e45e223be, already uses positive
  tail dominance as a power approaches sigma and obtains a direct
  full-row joint kinetic barrier. CVW uses this elementary dominance
  locally at a compact boundary, not as a new general principle.
- NBB, cutoff_nonlocal_bellman_barrier_box_occupation.md, blob
  ed9e174080de74c620edcde6bfefc5d36f348b72, explicitly justifies holding
  the same arbitrary row while positively mollifying a universal
  barrier. That same-row principle is retained in CVW8.
- HPG26 and its independent review supply the raw-X Gaussian heat
  convention and identify the nonlocalized fourth/fifth flux gate.
  CVW avoids that gate by changing the RISK WEIGHT, not the actual law.
- NLA supplies the actual smooth-stage natural flow and backward
  future field. PWW is compatible with CVW11 but is not needed to
  replace its ordinary work by a fresh receiving trace.

The compact subeigenweight and its exact native receiver-weighted
risk identity are the scoped calculation here. No exhaustive novelty
claim over the whole repository is made. No density, conditional
moment floor for the original law, or unrestricted Holder theorem
is concluded.

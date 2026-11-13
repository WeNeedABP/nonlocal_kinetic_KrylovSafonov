# Exact moving-age current and a deterministic-floor recent family

Date: 2026-11-13 UTC. Author: /root/current_bound.
Abbreviation: RMC, version 1.
Status: proved source/parameter ledger, observed comparison, and conditional
comparison interface. The heterogeneous signed current remains unpaid.
No target resolution is claimed.

## 1. Unchanged actual law, true additive births, and notation

Use SAC/MCS's same conservative natural law, observed original birth S,
immutable bit I, and full generator A=T+L_Q. The original even row, its
natural odd drift, complete tails, and every companion branch remain.
Let mu_c be its ordinary tagged population at elapsed age c, normalized
to mass one for notation. All formulas are homogeneous in finite mass.

Let K_l be convolution in velocity by the SAC Student density
Gamma_l(w)=l^(-d)Gamma(w/l), Gamma(y)=c<y>^(-2m), m=d+sigma.
Its true instantaneous receiving population is

 B_l(c)=K_l^*mu_c.

For each fixed l,h the ACTUAL seeded recent law is

 nu_(l,h)(c)=e^(-c/h)mu_c
       +int_0^c h^(-1)e^(-a/h)
                    B_l(c-a)P_(c-a,c) da.                         (RMC1)

P is the complete physical continuation. In particular the seed is
mu_0, NOT K_l^*mu_0. The later source timestamp is not observed.

Write H_tau for the unchanged TBC observation
O=X+tau V+W_tau^copy, with original S still observed. For a colored
output law P, write B(P)=min_u E_P(I-u)^2. For a current predictor u,
Loss_u(rho)=E_rho(I-u(O))^2, using the same observation H_tau.

At c=L-tau, allow differentiable deterministic l(tau),h(tau).
All identities are first on fixed positive copy floors and fixed
classical stages. They differentiate parameterized source densities,
never a physical coefficient.

## 2. Complete direct-column current

Put nu=nu_(l,h)(c), P=nu H_tau and u=P_1/P. Let C_Q(nu,u;tau)
be the exact TBC immutable current:

 C_Q=int P(do) int [
      2 Cov_nu(I,Q(V,w)|S,O=o) Delta_(tau w)u
      -(E_nu[Q(V,w)|S,O=o]-A0 ell(w))|Delta_(tau w)u|^2
                         ] nu_Levy(dw).                         (RMC2)

It includes the complete natural row and the true copy subtraction.
Its small-mark linear term has TBC's symmetric-PV convention.

Set k_h(a)=h^(-1)e^(-a/h) and
sigma_Gamma(y)=-d-y.grad log Gamma(y)
             =-d+2m|y|^2/(1+|y|^2).
Then |sigma_Gamma|<=C and int sigma_Gamma Gamma=0.
Let B_l^score(c) be the SIGNED source obtained by inserting
sigma_Gamma(w/l) into the actual convolution defining B_l(c).
Thus B_l^score=l partial_l B_l.

Differentiating RMC1 at FIXED c gives exactly

 h partial_h nu
   =(c/h)e^(-c/h)mu_c
       +int_0^c (a/h-1)k_h(a) B_l(c-a)P_(c-a,c) da,

 l partial_l nu
       =int_0^c k_h(a) B_l^score(c-a)P_(c-a,c) da.         (RMC3)

The coefficient measures in the first line have total mass zero.
The second line has no seed derivative. The full reverse-age Brier
envelope is

 d B(P)/d tau = C_Q(nu,u;tau)
       +[B(P)-Loss_u(B_l(c))]/h
       +(h'/h) Loss_u(h partial_h nu)
       +(l'/l) Loss_u(l partial_l nu).                  (RMC4)

This retains the literal birth edge, death, seed derivative, and
BOTH moving parameters. Every loss in RMC4 uses the SAME u.
For ROT's original diagonal l=tau^(1/sigma),
h=tau/(1+z), z=log(1/tau),

 l'/l=1/(sigma tau),
 h'/h=[1+1/(1+z)]/tau.                                 (RMC5)

The source is not replaced by an ordinary observed population.
The signed l derivative is not a derivative of the original row.

Legality follows either from RMC1 or actual marked weights:
h|partial_h L_h|<=C L_(2h), with the same fixed-l marks, and
|B_l^score|<=C B_l. These give local finite variation on every
positive l,h,tau strip. TBC supplies the full paired-PV current.

## 3. An observed comparison with the correct additive seed

For 0<=a<=min(c,tau), compare the true descendant
B_l(c-a)P_(c-a,c) H_tau with B_l(c)H_tau.

First apply BSC's focal-leg lemma to the reset state (X,V+w):
its actual end observation differs by at most C a/tau in colored
variation from X+(tau+a)(V+w)+W_tau. Next apply the same lemma to
the ORDINARY parent leg from (X,V), then add an independent tau w.
The two resulting free focal laws differ only by the dilation
(tau+a)w versus tau w. Student scaling gives total variation at
most C a/tau, uniformly in l. For a>tau use the mass bound.
Therefore

 ||B_l(c-a)P_(c-a,c)H_tau-B_l(c)H_tau||_(col,1)
                 <=C min(1,a/tau).                     (RMC6)

Both actual continuations retain every later jump. No derivative
of q and no spatial density is used.

The seed in RMC1 is different. Keeping it explicitly gives

 ||nu_(l,h)(c)H_tau-B_l(c)H_tau||_(col,1)
        <=2e^(-c/h)+C h/tau,     0<h<=tau.              (RMC7)

This is valid uniformly in l<=1. There is NO claim of an O(h/tau)
bound at c=0.

Let

 E_(l,h,L)(tau)
      =B(nu_(l,h)(L-tau)H_tau)-B(B_l(L-tau)H_tau).

The homogeneous Brier functional is 1-Lipschitz in colored variation,
so RMC7 also bounds |E|. At c=0 one has the useful exact SIGN

 E(L)=B(mu_0 H_L)-B(K_l^*mu_0 H_L)<=0.                  (RMC8)

Indeed the second output is the first output plus independent Lw.
This is ordinary data processing. It does NOT assert that a partial
mixture a mu+(1-a)K_l^*mu has smaller Brier risk than K_l^*mu.
That tempting mixture inference is generally unavailable because
Brier risk is concave and the predictor refits.

## 4. What the comparison transfers to: a genuine dilation current

The instantaneous receiving law can be written using the ORDINARY
parent plus an independent Y~Gamma:

 O=X_(L-tau)+tau V_(L-tau)+a(tau)Y+W_tau,
 a(tau)=tau l(tau).

Let u_b be its own posterior. Its exact derivative is

 J_b=C_Q^parent(mu,Y,u_b;tau)
          +(a'/a) E[sigma_Gamma(Y)(I-u_b(O))^2].         (RMC9)

Here C_Q^parent has formula RMC2 with the ORIGINAL parent row
Q(t,X,V,w), not Q(t,X,V+lY,w). Its independent noise includes aY.
The extra term also equals

 -2a' E[(I-u_b(O))Y.grad u_b(O)].                       (RMC10)

For l=tau^(1/sigma), a'/a=(1+1/sigma)/tau.
The scale score in RMC9 is bounded, so the generic estimate is only

 J_b<=C B(B_l H_tau)/tau,       0<tau<=1.                (RMC11)

The physical part uses TBC/DOP's generic small-mark bound and its
one-sided complete-tail bound; adding independent Y does not
invalidate the existing copy scores. The dilation is genuine and
can be of this critical order. No improved clock is inferred.

For ANY l(tau),h(tau) as above, the exact scalar identity is

 dB(nu H_tau)=J_b d tau+dE.                             (RMC12)

Thus all source, seed, h and l parameter terms in RMC4 are accounted
for if one uses RMC12. The unchanged physical row in RMC4 is not
silently identified with the different parent row in RMC9.

A caution about ROT's originally moving denominator is essential.
Even if |E|<=C epsilon/(1+z), coefficient-one amplification
G~1+z does not pay a bare dE with an O(epsilon) bound:
integration by parts includes

 int |G' E|d tau <= C epsilon int dz/(1+z),

which can grow like epsilon log Z_max. Only the COMPLETE residual
dE-Gamma E d tau, Gamma=-G'/G, is exactly G^(-1)d(GE).
This distinction is preserved below.

## 5. A deterministic fine floor can index its own characteristic

Fix a fine-floor parameter r>=r0, tau_f=e^(-r), and a common small
epsilon in (0,1]. On that entire characteristic choose

 l(tau)=tau^(1/sigma),
 h_r(tau)=epsilon tau/(1+r).                            (RMC13)

Thus h_r'/h_r=1/tau. At its fine endpoint this is precisely the
ROT short-age population with one extra factor epsilon.
Different deterministic r use different actual weighted populations,
but ALL their coarse populations are mu_0.

Write delta_r=epsilon/(1+r) and E_r for RMC8's difference.
On a fixed fine strip tau<=tau0<=L0/2, c=L-tau>=L0/2, RMC7 gives

 |E_r|<=C delta_r+C exp[-c0/delta_r].                   (RMC14)

In particular the coefficient-one maximum amplification C(1+r)
times this uniform bound is O(epsilon).

The compact coarse interval tau0<=tau<=L requires the seed.
RMC11--12 yield, with C0 independent of r and h,

 dB_recent <=C0 B_recent d tau+dE_r+C0|E_r|d tau.       (RMC15)

There is NO 1/h comparison clock in RMC15; the full source already
sits in the exact dE_r. Moreover

 int_(tau0)^L |E_r|d tau<=C delta_r,                    (RMC16)

since h_r(tau)<=delta_r(2L0) and
int_0^(L-tau0) exp[-c/(delta_r 2L0)]dc<=C delta_r.
The coarse endpoint E_r(L)<=0 is favorable.

Consequently suppose a candidate signed estimate on the fine strip
has a nonnegative remainder clock A, uniformly tight integral in L
and r, the coefficient-one clock Gamma=1/[tau log(e tau_*/tau)],
a nonnegative error measure, and the bare residual dE_r.
On {int A<=K}, the usual decreasing integrating factor W satisfies
int qW=W(tau_f)-1 and W(tau_f)<=C e^K(1+r).
On the fine strip RMC14 pays both the endpoint and int qW E_r by
C e^K epsilon. On the coarse interval W and q are structurally
bounded by RMC15, and RMC16 pays its seed. RMC8 pays the remaining
coarse endpoint with its sign.

Thus this deterministic-floor family genuinely permits a bare dE_r
error of total comparison cost C e^K epsilon. It avoids the
epsilon log r debt of the original moving denominator.
This is a CONDITIONAL scalar interface, not a bound for J_b or RMC4.

Uniform clock tightness in (r,L) suffices: discard bad L for each
deterministic r, then average over r. The coarse Brier face is the
same bounded function of L for every r, so uniform tightness bounds
the discarded coarse mass. No physical law is conditioned on a
clock event and no random fine floor is chosen.

## 6. ROT remains effective with epsilon and deterministic-floor averaging

At the fine endpoints of RMC13, the fixed-r count law is generated by
ROT's rotating marking with

 h_z=epsilon e^(-z)/(1+z),  kappa_z h_z=c_*epsilon/(1+z).

The physical law and each scale's genuine marked channel are unchanged.
For A_Z=int_0^Z L_z dz the same deterministic single-mark geometry gives

 W_Z<=B(1+Z)/epsilon,        E A_Z=Z.

The exact Poisson formula now implies, for every theta>=0,

 log E exp[theta epsilon A_Z/(1+Z)]
       <=theta epsilon+(epsilon/B)(exp(B theta)-1).       (RMC17)

Its Chernoff tail, integrated once, gives for K large

 E(A_n-Kn)_+
   <=C n epsilon^(-1) exp[-c epsilon K log(e+K)].

The harmless epsilon^(-1) prefactor follows by integrating the
decreasing tail; all constants are otherwise structural.
Using the finite dyadic maximum from ROT, take

 K_(M,epsilon)=
   (C/epsilon) [1+
     log(e+M/epsilon)/log(e+log(e+M/epsilon))].            (RMC18)

After increasing C once,
A_Z<=2K_(M,epsilon) Z+R_(c,M,epsilon) simultaneously for 1<=Z<=M,
with sup_c E R<=C. The correlated-threshold argument is unchanged.

The immutable fine budget at these endpoint populations is therefore

 int_(z0)^M int_(L0)^(2L0) B_recent^I(L,e^(-z))dL dz
                         <=C K_(M,epsilon).             (RMC19)

The displacement Cauchy estimate has the additional factor
epsilon^(-1/2), which is absorbed in K_(M,epsilon).
Compact z intervals have bounded mass and cause no new issue.

There is a sharper SAME-field transfer than ROT v1 used.
PCB21 and SAC19 give, for EACH FIXED l,h,

 int_pre-reward E[L_(l,h)|F-I|]dc<=C d_j,
 int_pre-reward E[L_(l,h)|U-I|]dc<=C d_j,                (RMC20)

uniformly in both parameters, on the already integrated first-source
family. At each fixed fine z, translating L to c and restricting to
the common strip preserves these bounds. Thus the integrated
true-variance correction for F or U in RMC19 is at most

 C d_j M,                                              (RMC21)

rather than the weaker C d_j M^2 from pointwise LCT. This does not
assert a pointwise-in-c improvement.

For example take M=alpha^(-rho1), R_-=alpha^(-rho0),
0<rho0<rho1, and

 epsilon=[log(e+log(e+1/alpha))]^(-1/2).

Then K_(M,epsilon)/log(M/R_-)->0, while epsilon->0.
This is exactly the fine-face size needed after coefficient-one
comparison and averaging the deterministic r in [R_-,M] with
density proportional to dr/(1+r).
The corrected same-field fine transfer itself only needs rho1<1.

## 7. Native work scale and the unresolved mathematical gate

The instantaneous recent bracket, Bellman curvature, and kinetic
variation retain PCB's C d_j/h bound. Along RMC13, at fixed tau
one first integrates the same r-column over L. Coefficient-one
location weighting then gives the explicit estimate

 int_(e^-r)^tau0 (1+log(1/tau)) C d_j/h_r(tau) d tau
                 <=C d_j(1+r)^3/epsilon.                (RMC22)

Hence for r<=M=alpha^(-rho1), rho1<1/3, these bounded-coefficient
work terms vanish with the preceding slowly decreasing epsilon.
This is only a budget for the already identified native work.
It is not a bound for an arbitrary source-posterior refit or a
claim that every term in RMC4 has been paid.

The remaining task is a genuine signed bound for the physical,
source and scale expression RMC4, or equivalently J_b in RMC9
with the correct posterior/law interfaces. RMC9 still contains
the original heterogeneous parent row and the real fresh-velocity
dilation. The critical generic bound RMC11 does not close the
target. Neither the rotating coupling nor the deterministic-floor
choice gives that missing sign.

## Exact source bindings

- ROT v1 1df4bf61d566a1642e39b3f6d25026b573dea449;
  independent audit 27ce8fc0247fea4f51768d21c8d5af1ca6dfdf42.
- SAC v1 8cb7aba2f85ab5f2476d59afb802e22eeabde1df.
- PCB v1 baf9ee27beb960309a751597b31b319747d9d51a.
- LCT v1 78fe9efaf48416da618348d26535321e1beffd5a.
- BSC v2 88882729ae4723847f06e644d59d3a4c33dbae9e.
- TBC f23d3bc7796fb18dc49b423d1a43ad40fd456cfc.
- TGL e667ac43b34b61b50d2e313fbb5fff8040d355d8.
- USL v1 25f466de084627b10a7087f61869d71e3cbd862d.
- HPT v1 58c0ca3bff86cb10b14414d3a658d63b5d6dd98f.
- LFB v2 c70dd6a3dca90da8b3718f11048982872a779bbe.
- GAC 369338011ea2f0a62edd4920776cbb9245f73264.

The exact original target remains open. Parent /root caught the
bare-E-prime amplification debt and the invalid partial-seed mixture
shortcut; both are explicitly repaired/scoped here.

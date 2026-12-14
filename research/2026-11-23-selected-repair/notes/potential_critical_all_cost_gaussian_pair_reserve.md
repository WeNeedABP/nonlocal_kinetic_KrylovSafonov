# Every fixed critical source-cost mixture has a positive fractional pair reserve

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **CAP37**.
Status: proved positive limiting reserve for every fixed finite critical
configuration, including exponential source rarity and nonbinary source
features. No uniform finite-p comparison for arbitrary varying priors is
asserted.

## 1. Exact sources and the improvement

Read CBM37, `potential_critical_binary_mixture_fractional_reserve.md`,
exact `7ff24a39e045a2ef6785674610c0577fe934452a`; CSV37,
`potential_critical_source_cost_variation_reserve.md`, exact
`35d922966e967f88af98e0150b25b2a4488691fb`; and RPS37,
`potential_critical_rare_pair_relaxed_reserve.md`, exact
`63fc80e2a1965d27c440d0f304c80b46f93b8da2`, with independent
audit `0d664d785fd911583e0f45f031d2d2793dc20313`. The precise
relaxed current is GBF37 `5dbd13c471136738fe1439a6da5b4061959399d9`,
audited at `0679d6fd79ca4ca02fbd9bacde227825ab75d37c`.

CSV retained an explicit amplified source-cost variation debit. The
Gaussian translation argument below removes that debit in the SAME
fixed-configuration limiting scope. It retains each actual old limiting
posterior-pair weight. It does not pay source costs by an unweighted
height budget, change a posterior into an independent physical pair,
or invoke Gaussian extremizers for arbitrary priors.

The geometric translation and its Gaussian Cauchy argument were sent
to `/root/proof_frontier` before this note was frozen. That agent
independently checked the orthogonal projection and supplied the
particularly simple final lower bound in A8 below. This shared
contribution is credited; a subsequent audit must disclose it.

## 2. The same fixed finite critical experiment

Normalize `Gamma=I_n` and `L^T L=I_d`. Fix distinct locations x_j,
positive prefactors q_j, rarity costs lambda_j>=0 with minimum zero,
and feature costs b_j in [0,+infinity], at least one finite. For
0<p<=1/4 let

    Z_p=sum_j q_j exp(-lambda_j/p),
    mu_p=Z_p^(-1)sum_j q_j exp(-lambda_j/p)delta_(x_j/sqrt(p)),
    nu_p=Z_p^(-1)sum_(j:b_j finite)
                 q_j exp[-(lambda_j+b_j)/p]delta_(x_j/sqrt(p)). (A1)

Thus nu_p<=mu_p and the feature is genuinely bounded. With k=c/p,
it is `u_j=exp(-b_j/c)`, with zero for an infinite cost. All data in
A1 are fixed before p tends to zero. Put beta_j=lambda_j+b_j.

Use the exact CSV rate functions

    B_0(y)=min_j[lambda_j+|y-x_j|^2/2],
    C_0(y)=min_(j:b_j finite)[beta_j+|y-x_j|^2/2],
    phi(y)=C_0(y)-B_0(y)>=0,
    H(s)=sup_y[phi(y)-|y-s|^2/2].                         (A2)

The function phi is continuous, piecewise affine, and grows at most
linearly. In particular H is finite, and all fixed Gaussian integrals
of exponentials of phi used below are finite.

Only base points j with lambda_j=0 survive in the old experiment.
Let q_j^0 be their normalized prefactors. For such a point j let T_j
be the colored sources c minimizing `beta_c+|x_j-c|^2/2`. On a winning
pair (j,c) write

    phi_j=phi(x_j)=beta_c+|x_j-c|^2/2,
    I_j=exp(-phi_j), g=x_j-c, a=L^T g.                   (A3)

The limiting colored posterior tie probabilities omega_(j,c) are
the actual Gaussian directional tie probabilities in CBM/CSV. Their
sum over T_j is one. CSV proves

    H(c)=beta_c,
    V_p -> V_*:=sum_(j:lambda_j=0)sum_(c in T_j)
                   q_j^0 I_j omega_(j,c)|a|^2.         (A4)

Here `V_p=p(1-p)int P_p R_p^p |L^T grad log R_p|^2`, with
`P_p=K mu_p`, `R_p=K nu_p/P_p`. In particular A4 is the actual
old covariance Fisher limit, not a newly fitted pair distance.

## 3. A second geometric shift of the old pair

For a winning pair define, for v in R^d,

    F(v)=phi(x_j+Lv)-phi_j,
    G(v)=H(c+Lv)-beta_c,
    Q(v)=1+exp(-F(v))-2exp(-G(v)/2).                    (A5)

CSV gives the pointwise limiting relaxed current as the sum of these
Q values with the nonnegative weights `q_j^0 I_j omega_(j,c)`.
The choice y=x_j+Lv in H proves G(v)>=F(v), hence
`Q(v)>=(1-exp(-F(v)/2))^2>=0`.

There is a second, decisive choice in the SAME supremum. Set

    y=x_j+L(v-a).

Then `y-(c+Lv)=g-La` is orthogonal to the range of L. Consequently

    G(v)>=F(v-a)+|a|^2/2.                              (A6)

Indeed the right side follows by inserting this y into A2 and using
`phi_j-beta_c=|g|^2/2` and `|g-La|^2=|g|^2-|a|^2`.
This retains the transverse component of the old pair exactly; no
assumption that the two phase points differ only in velocity is made.

Finally, using c as a trial colored source and B_0>=0 gives

    F(v)<=a.v+|v|^2/2.                                 (A7)

Neither A6 nor A7 charges beta_c or its variation.

## 4. An exact Gaussian translation inequality

Fix r>2, let W have distribution N(0,r I_d), and put

    z=|a|^2, x=E exp(-F(W)),
    eta_r=1/4-1/(2r)>0,
    C_r=(1+r)^(-d/2), b_r=r/[2(1+r)].

The Gaussian Radon--Nikodym formula and Cauchy give

    E exp[-F(W-a)/2]
      =E{exp[-F(W)/2] exp[-W.a/r-z/(2r)]}
      <=sqrt(x) exp[z/(2r)].

Together with A6 this proves

    E exp[-G(W)/2]<=exp(-eta_r z)sqrt(x),
    E Q(W)>=1+x-2exp(-eta_r z)sqrt(x)
            >=[1-exp(-eta_r z)](1+x).                  (A8)

The last line uses `2sqrt(x)<=1+x`; it is valid without any upper
bound or factorization of x. On the other hand A7 gives the exact
elementary Gaussian lower bound

    x>=E exp[-a.W-|W|^2/2]
      =C_r exp(b_r z).                                 (A9)

For 0<=z<=1, concavity gives
`1-exp(-eta_r z)>=[1-exp(-eta_r)]z`. For z>=1, use
`1-exp(-eta_r z)>=1-exp(-eta_r)` and `exp(b_r z)>=b_r z`.
Therefore A8--A9 prove the uniform pair estimate

    E Q(W)>=c_(d,r)|a|^2,
    c_(d,r)=[1-exp(-eta_r)]min{1,C_r b_r}>0.             (A10)

For example r=4 gives
`c_(d,4)=(1-exp(-1/8))(2/5)5^(-d/2)`.
The constant is independent of all source costs, rarity, number of
atoms, locations, prefactors, and posterior tie probabilities.

The large-distance part is essential: A8 alone gives only a clipped
distance. A9 supplies the incoming mass that pays the unbounded
quadratic Fisher. No incoming receiving term has been discarded.

## 5. Full stable reserve and limiting comparison

Let `nu_sigma(dv)=c_(d,sigma)|v|^(-d-sigma)dv` be the full
stable measure, with any fixed positive normalization. Its density
dominates a positive constant times the fixed N(0,rI_d) density:

    nu_sigma(dv)>=a_(d,sigma,r) Law(W)(dv),
    a_(d,sigma,r)>0.                                   (A11)

To see this, the ratio of the two densities is continuous and positive
away from zero and tends to infinity both at zero and at infinity.
Using Q>=0, A10 yields

    int Q(v)nu_sigma(dv)>=
               a_(d,sigma,r)c_(d,r)|a|^2.              (A12)

If the integral on the left is infinite, A12 has its usual extended
meaning. No large marks are removed. Small-mark integrability of an
individual limiting Q is not needed for the lower Fatou argument.

Write the precise GBF relaxed current at p as

    Bcal_p(h)=I_p+(1-p)I_(p,h)
              -(2-p)int nu_p B_p^(m/(m-1))
                              (B_p(.+h))^(-1/(m-1)),
    m=2/p, B_p=K R_p^(p-1),
    I_p=int P_p R_p^p,
    I_(p,h)=int P_p(y)R_p(y+h)^p dy.

It is nonnegative at every h by GBF. The exact CSV Laplace limits
give, for every fixed v,

    Bcal_p(Lv/sqrt(p))->
              sum_(j,c)q_j^0 I_j omega_(j,c)Q_(j,c)(v). (A13)

The finite-sum limit includes all exponentially rare colored sources
through their actual amplified old weights; it does not delete them
by their original small masses. Homogeneity and Fatou for the
nonnegative Bcal_p now show, for
`J_p=int Bcal_p(Lw)nu_sigma(dw)`,

    liminf_(p->0) p^(-sigma/2)J_p
                 >=C_(d,sigma)V_*,
    C_(d,sigma)=a_(d,sigma,4)c_(d,4)>0.                 (A14)

There is also a finite broad-Gaussian version:

    liminf_(p->0)E_(W_p~N(0,r I_d/p))Bcal_p(LW_p)
                          >=c_(d,r)V_*.               (A15)

If V_*>0, A4 turns these into the corresponding liminf ratios to
the ACTUAL Fisher V_p. If `L^T L=kappa^2 I_d`, normalize L by
kappa and restore `kappa^(sigma-2)V_*` in A14 and
`kappa^(-2)V_*` in A15, with W_p covariance
`r/(p kappa^2) I_d`. A general positive observation covariance is
handled by the initial whitening; the isotropic directional Gram
condition remains explicit.

## 6. What has and has not advanced

A14 removes the entire variation debit of CSV at fixed finite
critical configurations. It covers binary and nonbinary source
features, common and unequal height costs, exponential base rarity,
arbitrary Gaussian posterior ties, arbitrary ambient phase dimension,
and the full stable range 0<sigma<2. Its constants do not deteriorate
with those fixed data. The proof uses a literal old-pair identity and
a Gaussian translation, not an imported Gaussian-extremizer claim.

This remains a limiting theorem. No uniform convergence rate is
proved when the configuration, costs, features or number of atoms
vary with p. In particular it does not yet extend A14 to every
actual p-dependent prior by discretization. A finite-p version must
control the original Gaussian-noise defect and keep the same tilted
posterior weights. PFD37, exact
`0a41d8a227e676702e62adc39c707ef93e7b151f`, supplies a genuine
Cp defect between copy Fisher and the actual posterior-pair distance,
but it does not by itself supply that lower current.

The relaxation is a constant-floor analytic component. The true
receiving excess remains favorable there, as GMS37 proves; the
rough selected row, signed material/source price, and complete
deterministic or capped covariance-copy allocation still require
their own proved comparison. No unrestricted regularity claim is
made here.

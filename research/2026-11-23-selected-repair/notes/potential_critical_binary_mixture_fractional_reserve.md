# Critical finite binary mixtures retain a fractional reserve

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **CBM37**.
Status: proved critical-limit theorem for arbitrary fixed finite binary
point priors, with a configuration-independent limiting lower constant.
No uniform finite-p theorem or native-history realization is asserted.

## 1. Sources and why this is a different extension

Read GBF37, `5dbd13c471136738fe1439a6da5b4061959399d9`, audited at
`0679d6fd79ca4ca02fbd9bacde227825ab75d37c`; GMS37,
`6f0eb981f1b7ba3c1fdb9c21ef385a3876acd494`; RPS37,
`63fc80e2a1965d27c440d0f304c80b46f93b8da2`, audited at
`0d664d785fd911583e0f45f031d2d2793dc20313`; and GNR37,
`e3d54e30f6c4b02076da372394ddfee7c6e0b3b2`.

The root requested a step beyond individual Gaussian features. The
challenge worker's actual posterior-pair Fisher reduction suggested
keeping the old base/colored pair geometry explicit. That suggestion
is used here, but the proof below computes its finite-atom limit directly;
it does not invoke an unproved finite-p pair-current comparison.

Unlike GNR, the base and colored observations here are arbitrary finite
Gaussian mixtures. Unlike the exponentially rare part of RPS, their
source masses are fixed as p decreases. The distinction is substantive.

## 2. Actual finite experiment and exact relaxed current

Whiten the observation covariance to I_n. First normalize the physical
mark map by `L^T L=I_d`. Fix distinct points x_1,...,x_N in R^n,
positive masses q_j summing to one, and a nonempty color subset C of
the points. All of these data are fixed before p decreases. Put

    mu_p=sum_j q_j delta_(x_j/sqrt(p)),
    nu_p=sum_(k in C) q_k delta_(x_k/sqrt(p)).             (B1)

Thus the bounded source feature is exactly 1 on the colored atoms and
0 on the remaining atoms. Its power u^k has the same values for every
k=c/p. Smooth bounded receiving fields with these finitely many source
values can be chosen, but no native cap or actual evolved law is claimed.

Let K be the standard n-dimensional Gaussian and use

    P_p=K mu_p, A_p=K nu_p, R_p=A_p/P_p,
    f_p=R_p^(p/2), I_p=int P_p R_p^p,
    V_p=p(1-p)int P_p R_p^p |L^T grad log R_p|^2,
    B_p(z)=int K(y-z)R_p(y)^(p-1)dy,
    I_(p,h)=int P_p(y)R_p(y+h)^pdy.                       (B2)

The Gaussian observation makes R_p positive, even though some original
source features vanish. GBF's exact relaxed oriented current is

    Bcal_p(h)=I_p+(1-p)I_(p,h)
       -(2-p)sum_(k in C) q_k B_p(x_k/sqrt(p))
          [B_p(x_k/sqrt(p))/B_p(x_k/sqrt(p)+h)]^(p/(2-p)). (B3)

It is nonnegative for every h. Every actual receiver has at least this
value, plus its exact GMS surplus. At each fixed p the full stable
integral is finite: Bcal is smooth and O(|h|^2) at zero, and
`0<=Bcal_p<=I_p+(1-p)I_(p,h)<=2` at infinity. The Gaussian
backprojections are finite because log R_p has at most linear growth
at infinity for a finite mixture with a common covariance.

## 3. Exact critical rates and old posterior-pair weights

Write X={x_1,...,x_N}, and define

    phi(y)=dist(y,C)^2/2-dist(y,X)^2/2>=0,
    H(s)=sup_y [phi(y)-|y-s|^2/2].                        (B4)

Both squared distances contain the same |y|^2 term, so phi is a
continuous piecewise affine function and has at most linear growth.
Consequently H is finite everywhere. Fixed positive source masses
give, uniformly in y,

    p log R_p(y/sqrt(p))=-phi(y)+O_(X,q)(p).              (B5)

This is the elementary weighted finite log-sum-exp bound. Applying the
Gaussian Laplace upper and lower bounds, with the linear-growth tail
retained, gives for every fixed s

    p log B_p(s/sqrt(p)) -> H(s).                        (B6)

The additional factor 1-p in the backprojection exponent tends to one.
The quadratic Gaussian penalty uniformly controls its linear tail, so
there is no unbounded-domain loss in B6.

Two exact geometric properties are decisive:

    H(s)>=phi(s)>=0 for every s,
    H(c)=0 for every colored source c in C.              (B7)

Indeed `phi(y)<=|y-c|^2/2` for each colored c, while phi(c)=0.
This proves the second line. It is precisely the property that can fail
when colored source masses are exponentially rare in p.

For each base point x_j, let T_j be its nearest colored sources and set

    d_j=dist(x_j,C), phi_j=d_j^2/2, I_j=exp(-phi_j).

Let Y be a standard n-dimensional Gaussian. Among the distinct tied
points in T_j, choose the one maximizing `(c-x_j).Y`, and denote its
probability by omega_(j,c). The maximizer is unique off finitely many
Gaussian hyperplanes. Thus these are well-defined nonnegative weights
summing to one. They are the limiting ACTUAL colored posterior weights
at outputs x_j/sqrt(p)+Y, not independently sampled particles.

The actual base posterior concentrates on x_j at those outputs, while
the colored posterior has the just-described nearest-source limit.
Bounded convergence therefore gives

    I_p -> I_*:=sum_j q_j I_j,
    V_p -> V_*:=sum_j q_j I_j
                         sum_(c in T_j)omega_(j,c)|L^T(x_j-c)|^2, (B8)
    I_(p,Lt/sqrt(p)) -> sum_j q_j exp[-phi(x_j+Lt)].      (B9)

For B8's Fisher passage, the rescaled posterior score means are in
the fixed convex hull of the finite source points, so their squared
difference is uniformly bounded. At almost every fixed Y, the stated
posterior concentration gives its limit. No moment beyond the original
Gaussian output is needed.

The exact source identity also yields

    q_k B_p(x_k/sqrt(p))
        =int P_p R_p^p pi_(nu,k)(y)dy
        ->W_k:=sum_j q_j I_j omega_(j,x_k),              (B10)

where omega is zero if x_k is not nearest to x_j. This retains the
source/output pairing even when several base points feed one colored
source. It does not replace the actual prior by W_k.

## 4. The limiting current is a sum of nonnegative old pair values

Combining B3 and B6--B10, for each fixed t in R^d,

    Bcal_p(Lt/sqrt(p)) -> B_*(t)
       =sum_j sum_(c in T_j) q_j I_j omega_(j,c) Q_(j,c)(t), (B11)

where

    Q_(j,c)(t)=1+exp[phi_j-phi(x_j+Lt)]
                              -2exp[-H(c+Lt)/2].        (B12)

Every individual Q_(j,c) is nonnegative. To see this, put
`A=exp[phi_j-phi(x_j+Lt)]`. The choice y=x_j+Lt in B4 gives

    H(c+Lt)>=phi(x_j+Lt)-|x_j-c|^2/2
                           =phi(x_j+Lt)-phi_j.

Together with B7, this proves

    exp[-H(c+Lt)/2]<=min(1,sqrt(A)),
    Q_(j,c)>=1+A-2min(1,sqrt(A))>=0.                    (B13)

There is therefore no cancellation between different limiting pairs
when a physical cone is chosen for one of them. The pair is only a
decomposition of the actual same-slice limiting current; no joint
physical history or sourcewise optimizing row is attached to it.

Now let g=x_j-c and a=L^T g. Using c as a trial colored source and
`dist(x_j+Lt,X)^2>=0`,

    phi(x_j+Lt)<=|g+Lt|^2/2
                =phi_j+a.t+|t|^2/2.                   (B14)

Whenever `-a.t-|t|^2/2>=0`, B13--B14 imply the particularly useful
true lower bound

    Q_(j,c)(t)>=exp[-a.t-|t|^2/2]-1.                    (B15)

This is the Gaussian improvement obtained by moving the old base point
toward its actual nearest colored source in the physical mark direction.
The transverse separation is still present in I_j; it has not been
replaced by a velocity-only distance.

## 5. A full stable cone pays the directional pair distance

For every a in R^d and every 0<sigma<2,

    int Q_(j,c)(t)nu_sigma(dt)>=c_(d,sigma)|a|^2.         (B16)

For a=0 there is nothing to prove. Otherwise restrict to the fixed
angular portion satisfying `a.theta<=-|a|/2`.

If 0<|a|<=1, use radii `|a|/4<=r<=|a|/2`. Then
`-a.t-|t|^2/2>=|a|^2/16`. By exp(s)-1>=s, B15 is at least
`|a|^2/16` throughout this cone annulus. Its stable mass is a positive
constant times |a|^(-sigma), so the resulting value is at least
`c|a|^(2-sigma)>=c|a|^2`.

If |a|>=1, use instead the fixed radii `1/4<=r<=1/2`. The same
quantity is at least |a|/16. Now exp(s)-1>=s^2/2 gives a lower
value `|a|^2/512` on a cone annulus of fixed positive stable mass.
This proves B16 in both cases. Every excluded mark has nonnegative
pair value by B13 and remains available in the full current.

Set beta=sigma/2 and

    J_p=int Bcal_p(Lw)nu_sigma(dw).

The exact stable rescaling is

    J_p/p^beta=int Bcal_p(Lt/sqrt(p))nu_sigma(dt).

All prelimit integrands are nonnegative. Fatou, B11, and B16 therefore
prove the critical-mixture theorem

    liminf_(p->0) J_p/p^beta >=c_(d,sigma) V_*.           (B17)

If V_*>0, this is equivalently
`liminf J_p/(p^beta V_p)>=c_(d,sigma)`.
The constant is independent of the finite number of atoms, their fixed
positive masses, positions, color subset, and tie multiplicities.
For a general scalar-block physical map `L^T L=kappa^2 I_d`, rescale
the physical marks by kappa and restore the factor:

    liminf J_p/[p^beta kappa^(sigma-2)V_p]
                                       >=c_(d,sigma)     (when V_*>0). (B18)

The theorem applies separately to both slots of a binary partition;
summing the same-prior slot currents gives the corresponding two-color
statement. It does not require the two slots to share a nearest-source
matching.

## 6. Why this does not yet give a finite-p mixture theorem

The uniformity in B17 is a uniform LIMITING lower constant for each
fixed finite configuration. The proof does not give a uniform p at
which a prescribed fraction of that bound is achieved as the prior
itself changes with p. In particular:

* If a source mass is `exp(-lambda/p)`, the rate functions contain
  lambda, and H(c) need not be zero. The crucial cross term in B13
  can then exceed one. RPS handles its special three-atom rarity
  family, but it does not settle arbitrary rare mixtures.
* If u has nonbinary source values, `u^k=exp[c log(u)/p]` contributes
  a nonzero source cost to the same rate. This also changes B7 and
  must be reconciled with the actual height/source ledger.
* In a finite discretization, the elementary O(p) rate error in B5
  depends on the source weights. Its amplified colored source weight
  is not automatically controlled by ordinary prior entropy. A rare
  local colored packet can be amplified by its actual posterior.

Consequently a p-dependent approximation of an arbitrary actual law
cannot simply insert B17 and pass to a uniform current. The required
defect estimate, rare-source transfer, selected rough-row control, and
native parameter order remain open. B17 is a positive arbitrary-finite-
mixture critical theorem and a precise geometric mechanism to test in
those missing steps, not a claimed proof of the target regularity.

# Full passive rectangle for any two phase atoms

Date: 2026-10-26. Author: `/root/clock_hessian`.
Status: auxiliary theorem with written proof, self-checked; independent
audit requested. The general-prior target remains open.

This removes the equal-initial-velocity restriction in BFR. It also gives
an abstract d-dimensional version when the independent copied covariance
is C_h tensor I_d and each current jump map is odd and uniformly Lipschitz.
It does not assert that every multidimensional kernel in the original
launch has already been represented by such maps.

Inputs: `binary_passive_full_rectangle_bound_20261026b.md`
(51b0539d739d9c618ee05f22a0b23b69b049e026),
`unconditional_clock_entropy_balance_20261026b.md`
(a356f8f9c32197264d407f4c106c30b1e9e71d20), and
`stable_clock_fixed_prior_variance_20261026.md`
(4b7e49783f393cd424866991dc65bc04b9e83907).

## TPA1. The theorem and notation

Let 0<alpha<1, p_*=2alpha (denoted sigma elsewhere), and let S be a
positive alpha-stable subordinator. Put

    C_h=[[M_2(h),-M_1(h)],[-M_1(h),M_0(h)]],
    M_j(h)=integral_0^h u^j dS_u.

The independent observation Gaussian has covariance 2a(C_h tensor I_d),
with 0<a_0<=a<=a_1<infinity. Fix two distinct states z_0,z_1 in R^(2d),
probabilities 1-pi,pi with fixed 0<pi<1, and labels L=0,1. For every
current clock length q>0, let the endpoint state from z_i be

    z_i + (0,T_(q,i)(B_q)),

where B_q is N(0,q I_d), independent of the copy and state, and every map
T_(q,i):R^d->R^d is odd and L_*-Lipschitz. Allow arbitrary measurable
q-dependence. Define the unconditional passive first variation using the
PRE-posterior m=q_col/p_mass:

    T_pass(q,h,a)=integral [2m(q_1-q_col)-m^2(p_1-p_mass)].  (TPA1.1)

Then, for nu(dq)=c_alpha q^(-1-alpha)dq,

    E_copy integral_0^infinity dh integral_0^infinity nu(dq)
        integral_(a_0)^(a_1) |T_pass(q,h,a)| da/a <= C.      (TPA1.2)

Here C depends on d,alpha,clock normalization,pi,L_*,a_0,a_1, but not on
the pair z_0,z_1, its phase direction, or the maps. The same claim with
the square of the label difference holds for any two real labels.

The main new ingredient is a direction-uniform inverse regression
moment of the stable kinetic copy, proved from its Poisson Laplace
formula in TPA4. A generic bound by its condition number would not suffice.

## TPA2. A Gaussian binary first-variation lemma

Fix a positive definite covariance Sigma on R^(2d), two states with
separation delta=z_1-z_0, and midpoint translated to zero. Write

    beta=Sigma^(-1)delta,    D=delta^T Sigma^(-1)delta>0,
    V=|beta_v|^2.

The pre-posterior is logistic(ell+beta dot o), where
ell=log(pi/(1-pi)). As in BFR, for psi_i=2i m-m^2,

    T_pass=E[psi_L(z_L+G+(0,J_L))-psi_L(z_L+G)].            (TPA2.1)

Oddness gives E J_i=0, and Lipschitz continuity gives
E|J_i|^2<=d L_*^2 q. Since the Hessian of psi_i along a velocity increment
j is bounded by C|beta_v dot j|^2, centered Taylor expansion implies

    |T_pass|<=C q V.                                      (TPA2.2)

The loss representation psi_i=i^2-(i-m)^2 also gives |T_pass|<=2.
For the sharper classification bound, under label i the correct-sign
logit has mean (2i-1)ell+D/2. Its noise is the sum of a normal with
variance D and (2i-1)beta_v dot J_i. The bound
|J_i|<=L_*|B_q| and the standard Gaussian radial tail give

    P(|beta_v dot J_i|>t)
        <=C_d exp[-c_d t^2/(L_*^2 q V)].                   (TPA2.3)

This inequality is interpreted trivially if V=0. Split the logit loss
at D/8 when D is large relative to |ell|. The Gaussian and jump tails,
by a union bound, give

    |T_pass|<=C exp[-c D^2/(D+q V)].                       (TPA2.4)

For bounded D the same statement follows by enlarging C, because the
exponent is at most D. Constants in this section absorb d,L_* and pi.
No independence between the components of J_i is used.

If V=0, (TPA2.1) is zero. Otherwise integrate in q. First, (TPA2.2)
and boundedness give, by BFR4.1,

    integral_0^infinity q^(-1-alpha)|T_pass|dq <=C V^alpha.

For a second bound split at q=D/V. Below this value, (TPA2.4) is at
most C exp(-cD/2), so the minimum with (TPA2.2), integrated over the
larger domain (0,infinity), is at most

    C V^alpha exp[-c(1-alpha)D/2]
       <=C V^alpha D^(-2alpha).

Above D/V, the exponent in (TPA2.4) is at least cD^2/(2qV), and integrating
that exponential over all q>0 gives C(V/D^2)^alpha. Thus

    integral_0^infinity q^(-1-alpha)|T_pass|dq
       <=C |beta_v|^(2alpha) min(1,D^(-2alpha)).           (TPA2.5)

Both separate bounds hold for every D>0, not only asymptotically, and
are uniform when the jump map depends on q.

## TPA3. The stable-copy estimate that is needed

At h=1 let C=C_1, Sigma=2a(C tensor I_d). We claim, for every delta!=0,

    E_copy |beta_v|^(2alpha)<=C |delta|^(2alpha),
    E_copy |beta_v/D|^(2alpha)<=C |delta|^(-2alpha).        (TPA3.1)

The first statement follows from
|beta_v|<=C|delta|lambda_min(C)^(-1) and FPV5's negative moments.
Tensoring C with I_d does not change its least eigenvalue. The second
statement is not inferred from a condition-number moment; it is proved
next from the exact shared stable clock.

By (TPA2.5) and the two separate estimates (TPA3.1),

    E_copy integral_0^infinity q^(-1-alpha)|T_pass|dq
       <=C min(|delta|^(2alpha),|delta|^(-2alpha)).         (TPA3.2)

## TPA4. Exact inverse-regression moment by the Poisson Laplace formula

Write delta=(x,v), x,v in R^d, and F(u)=x+uv for 0<=u<=1. The factor
2a and the determinant of C cancel in beta_v/D. Direct matrix inversion
therefore gives the vector identity

    beta_v/D
      = [integral_0^1 u F(u)dS_u] /
                         [integral_0^1 |F(u)|^2dS_u].     (TPA4.1)

Set Q=integral |F|^2dS and A=integral_0^1 |F(u)|^(2alpha)du>0.
For every nonnegative measurable g for which the right side is finite,

    E [integral g(u)dS_u / Q]
       = [integral_0^1 g(u)|F(u)|^(2alpha-2)du]/A.          (TPA4.2)

To verify it, write 1/Q=integral_0^infinity e^(-tQ)dt and use Tonelli.
For the Poisson measure with intensity du c_alpha q^(-1-alpha)dq,

    E exp(-tQ)=exp(-k_alpha A t^alpha),
    E [integral g dS exp(-tQ)]
       =exp(-k_alpha A t^alpha)
          c_alpha Gamma(1-alpha)t^(alpha-1)
              integral g|F|^(2alpha-2)du,

where k_alpha=c_alpha Gamma(1-alpha)/alpha. Integration in t gives
(TPA4.2). The at-most-one zero of the nonzero vector affine function F
has Lebesgue measure zero and contains no Poisson atom almost surely.
Thus ratios involving F below are well defined at all clock atoms.
The formulas also follow by positive truncation if an intermediate
integral is infinite; we use them only with finite right sides.

At each jump (u_j,q_j), define weights
w_j=q_j|F(u_j)|^2/Q. They are nonnegative and sum to one. Then the ratio
in (TPA4.1) equals sum_j w_j u_j F(u_j)/|F(u_j)|^2.

If p_*=2alpha>=1, convexity of the p_* power of the Euclidean norm gives

    |beta_v/D|^p_*
       <= sum_j w_j u_j^p_* |F(u_j)|^(-p_*).

Applying (TPA4.2) with g=u^p_*|F|^(2-p_*) cancels every power of F in
the numerator:

    E |beta_v/D|^p_* <= [integral_0^1 u^p_*du]/A.           (TPA4.3)

If 0<p_*<1, first use the triangle inequality and (TPA4.2):

    E |beta_v/D|
       <= [integral_0^1 u |F(u)|^(p_*-1)du]/A.             (TPA4.4)

For |delta|=1 the numerator here is uniformly bounded. Indeed if
|v|<=1/2 then |F(u)|>=sqrt(3)/2-1/2. Otherwise project F onto v/|v|;
since p_*-1 is negative, |F|^(p_*-1) is bounded above by the corresponding
absolute scalar affine function to that power. Its integral is uniformly
finite because its slope is at least 1/2 and p_*-1>-1. Its values lie in
a fixed bounded interval. Finally Jensen's inequality for the concave
p_* power gives E|beta_v/D|^p_* <=(E|beta_v/D|)^p_*.

For either case A>=c_(p_*)|delta|^p_*. An explicit justification is
|F(u)|<=sqrt(2)|delta| and, because p_*<2,

    A>= (sqrt(2)|delta|)^(p_*-2) integral_0^1|x+uv|^2du,
    integral_0^1|x+uv|^2du
       =|x|^2+x dot v+|v|^2/3 >=c(|x|^2+|v|^2),

where c is the positive least eigenvalue of [[1,1/2],[1/2,1/3]].
Homogeneity in delta now turns (TPA4.3--4) into the second claim of
(TPA3.1), for every d>=1. This is the desired direction-uniform bound.

## TPA5. Integrate all copy durations and all phase directions

Use the marginal copy scaling from BFR and put gamma=1+1/(2alpha).
At each h the rescaled phase separation and current-clock variable are

    delta_h=(h^(-gamma)x,h^(-1/(2alpha))v),
    k=q h^(-1/alpha).

The rescaled jump maps are still odd and L_*-Lipschitz. The measure is
again dh nu(dq)=c_alpha(dh/h) k^(-1-alpha)dk. Put r(h)=|delta_h|.
For every nonzero delta this is strictly decreasing from infinity to
zero, and

    -d log r(h)/d log h
       =[gamma h^(-2gamma)|x|^2
           +(1/(2alpha))h^(-1/alpha)|v|^2]/r(h)^2
       in [1/(2alpha),gamma].                             (TPA5.1)

Consequently (TPA3.2) gives

    E integral dh nu(dq)|T_pass(q,h,a)|
       <=C integral_0^infinity min(r(h)^p_*,r(h)^(-p_*))dh/h
       <=2alpha C integral_0^infinity min(r^p_*,r^(-p_*))dr/r
       =2C<infinity.                                      (TPA5.2)

The coefficient in the last equality uses p_*=2alpha. Integrating da/a
on its fixed interval proves (TPA1.2). If the two states coincide, their
pre-posterior is constant and the first variation is identically zero;
that latent two-label case may be added separately.

## TPA6. Scope and the next obligation

The positive result now covers every two-atom phase prior, in every
abstract copied-Gaussian dimension described in TPA1. It depends on the
actual shared stable-copy geometry, not on replacing the copied covariance
by an independent denominator. Together with UCE and AVI it removes the
binary coding obstruction for the entire current-clock/copy rectangle.

It does not pass automatically to arbitrary many-atom or continuous
priors. The Gaussian posterior denominator depends on the whole mixture,
and two-point bounds cannot simply be averaged over pairs. Uniform
microscopic cutoff vanishing, physical-time occupation, and local exits
also remain unproved. The exact unrestricted Holder problem is not solved.

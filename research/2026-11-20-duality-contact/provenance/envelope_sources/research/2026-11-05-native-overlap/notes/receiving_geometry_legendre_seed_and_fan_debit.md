# A common receiver seed controls Legendre height; two ballistic fans expose the signed debit

Date: 2026-11-05. Author: `/root/receiving_pressure`, incorporating the
mean-coordinate renormalization suggested independently by `/root`.
Abbreviation: GSE.

Claim status: **WRITTEN AUXILIARY PROOF; independent audit requested.**
The initial covariance and mean-coordinate height bounds are proved.
The two-fan identity gives an exact source-paid necessary debit for a
complementary native family. An upper bound for that signed debit is
not proved; no positive-volume native overlap or target resolution is
claimed.

## 1. Native input and fixed Gibbs convention

CML and GBR supply a common actual prelimit time `s_j`, distinct actual
minimum positions `x_(j,i)` in one compact, and a uniform bound

    e_(j,i)=h_(j,i)-m_(j,i)(t)>=0,
    int_(B_R) e_(j,i)(s_j,x_(j,i),v)dv<=K_R,       i=0,1.       (GSE1)

Every receiving ball is fixed before the native index. The relevant
proofs are CML, `receiving_geometry_coercive_minimum_location.md`,
blob `d02ecf1d6b88db9cd3fc1df2d4379a92aeaac25d`, and GBR,
`receiving_geometry_good_blocks_relative_envelopes.md`, blob
`3232220eba729bd41ffaa164cce58ae9296ce864`. One can work in their
fixed natural rescaled block, or on any prescribed finite physical
strip; constants below retain that choice.

Fix a smooth probability density `chi`, supported in a ball `B_S`,
positive on its interior, and fix `b,theta>0`. In particular
`int chi=1`. Use the original full receiving operator throughout.
For one finite-index field `e>=0`, define

    q_c(v)=chi(v) exp[-(e(v)+b|v-c|^2)/theta],
    rho(c)=int q_c,       H(c)=-theta log rho(c),
    pi_c=q_c/rho,         beta(c)=E_(pi_c)v,
    Sigma(c)=Cov_(pi_c)(v).

All sources in this section are at one fixed classical `(t,x)`.
The moment and inverse-mean identities are GCF,
`receiving_geometry_gibbs_center_cofactor_balance.md`, blob
`0d16a2ed6474a7bb97a476bedd7ea19bf88a5cf1`. Since the prior is
positive inside its ball, `c -> beta(c)` is a diffeomorphism onto
`B_S`. For `u in B_S`, let `c(u)` be its inverse and set

    Phi(u)=H(c(u))-b|c(u)-u|^2,
    F(u)=Phi(u)+b|u|^2.                                   (GSE2)

The prior only weights source velocities. It does not replace or
cut off any receiver in the original collision operator.

## 2. Exact variational identity and a pointwise inner-mean bound

For probability densities `p` with mean `u`, let
`KL(p|chi)=int p log(p/chi)`, interpreted as positive infinity when
absolute continuity or integrability fails. The exact identity is

    Phi(u)=min_(p: int vp=u)
          [int e p+b int|v-u|^2 p+theta KL(p|chi)].           (GSE3)

The unique minimizer is `pi_(c(u))`. Indeed the expression for any
such `p`, minus its value at `pi_(c(u))`, is exactly
`theta KL(p|pi_(c(u)))`: the linear center term cancels by the mean
constraint. This proves both minimality and the formula without a
formal Lagrange-multiplier assumption.

Since the prior is a probability density, every term on the right
of (GSE3) is nonnegative. Thus

    Phi>=0,      E_(pi)e<=Phi,      KL(pi|chi)<=Phi/theta.    (GSE4)

Suppose `int_(B_R)e<=K`, where `R<S`, and `chi>=chi_*>0` on `B_R`.
Choose `r_2<R` and `eta>0` such that `r_2+eta<R`. For every
`|u|<=r_2`, use the uniform density on `B_eta(u)` in (GSE3). It gives

    0<=Phi(u)<=K/|B_eta|+b d eta^2/(d+2)
                       +theta log[1/(chi_* |B_eta|)]
                 =:M_seed.                                (GSE5)

The logarithmic quantity is nonnegative because `chi_*|B_eta|<=1`.
The bound is pointwise throughout the inner mean ball, uniform in
the native index, and uses only the actual L1 seed in (GSE1).

The derivative identities are

    F_u=2b c(u),       F_uu=theta Sigma(c(u))^(-1).          (GSE6)

In particular F is convex. For `0<r_1<r_2`, convexity, `F>=0`, and
the upper bound `F<=M_seed+b r_2^2` on `B_(r_2)` give

    |c(u)|<=[M_seed+b r_2^2]/[2b(r_2-r_1)]
                 =:C_seed,       |u|<=r_1.                  (GSE7)

To verify the gradient bound, test the supporting plane at u against
the point `u+(r_2-r_1) F_u/|F_u|` in the larger ball.

## 3. Quantitative covariance and a legitimate initial center moment

For `|c|<=C_seed`, Jensen's inequality on `B_R` gives

    rho(c)>=chi_* |B_R|
       exp[-K/(theta |B_R|)-b(R+C_seed)^2/theta]
       =:rho_*>0.                                        (GSE8)

Also `rho<=1` and `pi_c<=||chi||_infinity/rho_*`. The support
bound gives `Sigma<=S^2 I`. The entropy/determinant estimate GSP12
then gives the explicit matrix lower bound

    Sigma>=kappa I,
    kappa=(2 pi e)^(-d)(rho_*/||chi||_infinity)^2
                                      S^(-2(d-1))>0.       (GSE9)

Indeed `det Sigma>=(2 pi e)^(-d)(rho_*/||chi||_infinity)^2`, and
all the other eigenvalues are at most `S^2`. Thus on this initial
inner mean ball the inverse center map and the actual center
Jacobian are quantitatively nondegenerate. These constants may be
small, but are fixed before the native index.

Let `a=2b/theta`, `J=det Sigma`, and
`Omega_seed=beta^(-1)(B_(r_1))`. This center domain is bounded by
(GSE7), and change of variables gives the legitimate initial moments

    int_(Omega_seed) J dc=a^(-d)|B_(r_1)|,
    int_(Omega_seed) J Phi(beta(c))dc
                         <=a^(-d) M_seed |B_(r_1)|.        (GSE10)

This controls the renormalized Legendre height. It does not assert
integrability of `JH` over all centers, or discard a true center face
at later times. No spatial neighborhood of the original seed fiber
has been granted an L1 bound by this argument.

## 4. A low relative-entropy seed on a suitably large common ball

For an application to two common-endpoint fans, it is useful to make
the coefficient of theta in the seed arbitrarily small. The uniform
small-ball trial in (GSE5) is not needed for this refinement.

Choose a fixed smooth radial probability density `chi_1`, positive
inside `B_1`, and put `chi_R(v)=R^(-d)chi_1(v/R)`. Define

    Z(ell)=int_(B_1) chi_1(w) exp(ell dot w)dw.

The map `ell -> grad log Z(ell)` has value zero and a positive scalar
covariance matrix at zero. The inverse function theorem on one fixed
small neighborhood therefore supplies, for `|u|<=epsilon_0 R`, a
tilted prior density

    p_u(v)=chi_R(v) exp[ell(u) dot v/R]/Z(ell(u)),
    int v p_u(v)dv=u,

with constants depending only on the chosen prior and dimension such
that

    p_u<=C R^(-d),
    KL(p_u|chi_R)<=C |u|^2/R^2.                            (GSE11)

The second estimate follows by Taylor expansion of `log Z` at zero,
or its bounded Hessian on that fixed neighborhood; the first follows
from bounded ell and the compact prior support. Substitution in
(GSE3) gives

    Phi(u)<=C R^(-d)K_R+bR^2+theta C |u|^2/R^2.            (GSE12)

Thus, for any fixed compact set of required mean velocities, first
choose a sufficiently large COMMON receiver ball R so its last
coefficient is small. After the corresponding actual `K_R` has been
fixed, choose a finite theta large enough to dominate
`C R^(-d)K_R+bR^2`. Both choices precede the native index. This is a
small initial relative-entropy statement, not a propagated one.

## 5. An exact entropic separation for the complementary native pair

Suppose at one spacetime source the two nonnegative relative fields
satisfy, on the whole common prior support,

    e_0(v)+e_1(v)>=L>=0.                                  (GSE13)

For the native complementary fields one can take
`L=L_j=1/alpha_j-2M_H` once this is nonnegative, by retaining their
positive common barrier and the fixed-strip upper bound for both
actual minima. More precise barrier credit may also be kept.

For every v, convexity of the exponential and (GSE13) imply

    exp[-e_0(v)/theta]+exp[-e_1(v)/theta]
                                      <=1+exp[-L/theta].    (GSE14)

Integrate against the probability prior and use the arithmetic-
geometric mean inequality. The unconstrained entropy minima
`U_i=-theta log int chi exp[-e_i/theta]` obey

    U_0+U_1>=2theta log[2/(1+exp[-L/theta])].

The constrained expression (GSE3) is at least `U_i`, because its
quadratic variance term is nonnegative. Hence, for ANY two admitted
means at the SAME spacetime source,

    Phi_0(u_0)+Phi_1(u_1)
          >=2theta log[2/(1+exp[-L/theta])].                 (GSE15)

For the native pair the right side tends to `2theta log 2` at fixed
theta. This algebraic separation uses literal simultaneous prelimit
receiver values. It needs neither a common minimizing velocity nor
a lower-contact trace at the limiting source.

## 6. Two common-endpoint ballistic fans and their true signed debit

Return to the common actual seed time `s_j` and positions `x_(j,i)`.
Fix a duration `tau>0`, a bounded endpoint domain D of positive volume,
and a buffered source strip. Set

    u_(j,i)(y)=(y-x_(j,i))/tau,
    X_(j,i)(r,y)=x_(j,i)+(r-s_j)u_(j,i)(y),
    s_j<=r<=s_j+tau,       y in D.                           (GSE16)

Both colors end at the SAME `(s_j+tau,y)`. Choose the common prior
ball so all these mean velocities belong to the small inner mean
region used in (GSE12). All physical source positions and velocities
in the construction then lie in fixed compacts before the native
index. The inverse centers at later times need not remain uniformly
bounded; the mean-coordinate formula below does not omit their cost.

GCF12, applied to the relative field, is the exact finite-index identity

    (partial_t+u dot grad_x)Phi_(j,i)
       =E_pi[g_(j,i)^exact]-m_(j,i)'
        -E_pi[L_(k_j)h_(j,i)]-Sigma_(j,i):Phi_(j,i),xu,

    g_(j,i)^exact=T h_(j,i)+L_(k_j)h_(j,i).                  (GSE17)

The source symbol here is distinct from the nonnegative GMT minimum
defect. Every expectation uses the inverse-mean Gibbs density at the
same `(r,X_(j,i)(r,y),u_(j,i)(y))`. The collision mean uses the
original source row and full receiving exterior; it has no automatic
nonnegative sign.

The essential-source convention is legitimate on these fans. For
each `r>s_j`, the map `y -> X_(j,i)(r,y)` has nonzero determinant
`[(r-s_j)/tau]^d`. Thus spacetime null source sets pull back to null
sets in `(r,y)`; Fubini in the source velocity then applies to the
Gibbs expectation. The initial slice has zero time measure. This
argument is specific to the ballistic fan and does not justify a
trace on a prescribed minimum-started Gibbs trajectory.

Assume the native one-sided source cap is `a(r)+epsilon_j`. Since
the Gibbs mean in (GSE17) is positive, its source contribution is at
most the ACTUAL minimum defect

    a(r)+epsilon_j-m_(j,i)'(r).

Integrate along (GSE16), then over D, retaining the exact minimum
increments. If the sum of those defect integrals is at most B, the
result is

    sum_i int_D Phi_(j,i)(s_j+tau,y,u_(j,i)(y))dy
       <=2M_seed |D|+B|D|+mathfrak_D_j,                    (GSE18)

where the only remaining signed debit is

    mathfrak_D_j=
      -sum_i int_(s_j)^(s_j+tau) int_D
        [E_pi L_(k_j)h_(j,i)+Sigma_(j,i):Phi_(j,i),xu]
             (r,X_(j,i)(r,y),u_(j,i)(y))dy dr.               (GSE19)

The exact finite-index minimum increments telescope, so their full
limiting defect measures, including singular downward losses, remain
paid. B can be the GMT finite-strip bound or the GBR good-block bound.
No signed Gibbs source multiplier is used in (GSE18).

Combine the endpoint separation (GSE15) with (GSE18). A native sharp
family NECESSARILY has

    liminf_j mathfrak_D_j
       >=|D|[2theta log 2-2M_seed-B].                       (GSE20)

The seed parameters in (GSE12) may be fixed so this right side is
strictly positive, indeed a fixed positive multiple of `theta|D|`.
This gives a concrete signed source/receiver obligation. An upper
bound smaller than that number would close this native interaction;
such an upper bound is not established here.

## 7. Faces and scope retained

The change to mean coordinates removes the artificial quadratic
center growth from the height. The GCF center drift has NOT become
free: its effect is the exact mixed covariance term in (GSE17)--19.
Integrating that term by parts produces true mean-domain and spatial
faces and derivatives of the covariance. None has a proved favorable
sign. If one instead works in the inverse center domain, those are
the corresponding moving center faces of GCF7--9.

The initial estimate (GSE9) does not propagate by itself. At later
sources the covariance, inverse center map, and receiving height may
concentrate, and the L1 estimate from an actual NET path cannot be
assigned to this different ballistic-fan population. The fan source
trace is justified above; its receiving and mixed-flux debit is still
the exact unpaid quantity. In particular (GSE20) is a necessary debit
for a hypothetical native failure family, not a bound contradicting
that family.

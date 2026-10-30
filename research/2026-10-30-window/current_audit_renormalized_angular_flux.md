# Independent audit of the low-order renormalized angular flux

Date: 2026-10-30. Auditor: `/root/sharp_current`.
Verdict: **NO_GAP_FOUND**.

Frozen source: `scalar_renormalized_angular_adjoint_all_orders.md`,
Git blob `03a7b6bf2967a41c6b9ab457accb72270e640022` (RAE).
I read the complete source and independently reconstructed every
renormalization, convergence, dyadic-mean and BV step. I did not
contribute the signed-flux or compact-head/small-tail argument.

## ARF1. Exact scope

For 0<sigma<=1, finite positive F, beta>=3 and an arbitrary Borel
increment-even stable-comparable row, RAE proves that the stated
angular stationary identity forces F=0. Total finiteness of F is an
explicit hypothesis, not a conclusion inferred from a weaker tail.
No state or mark regularity, angular density, or first moment is used.

The original paired generator is globally bounded on each compact
smooth test, so its integral against F is absolutely finite. The
transport and zeroth-order angular terms have compactly supported
tests and are also absolutely defined.

## ARF2. Renormalized primitive and local integrability

The tail K_v(r)=integral_r^infinity a(v,w)w^(-1-sigma)dw is positive
and bounded between lambda r^(-sigma)/sigma and
Lambda r^(-sigma)/sigma. The primitive P_v(r)=-integral_1^r K_v(u)du
therefore decreases to negative infinity at infinity. At zero it is
finite for sigma<1 and has an integrable positive logarithmic
singularity for sigma=1.

Subtracting the eta-averaged reference is constant in y for each fixed
departure v and does not affect the second distributional derivative.
For sigma<1,

    |P_v(r)-P_v(s)|<=C|r-s|^(1-sigma),

and the reverse triangle inequality gives the uniform bound
|h_v(y)|<=C(1+|y|)^(1-sigma), independent of v. For sigma=1 the bound
is Lambda|log(r/s)|. If v is far from the fixed observation and
reference intervals, their distance ratio is uniformly bounded. If v
lies in a fixed bounded set, the local integrals of the two logarithmic
singularities are uniformly bounded; boundedness of eta pays the
reference term. Thus the local y-integral is uniformly bounded in v,
and finite F pays absolute integration.

The averaged reference is essential: a single reference evaluation
could be infinite at an atom of F. The actual definition avoids this
problem, including when F has arbitrary atoms.

## ARF3. Exact full-mark identification

The truncated kernel

    j_R(v,y)=integral_0^R (w-|y-v|)_+
                                      a(v,w)w^(-1-sigma)dw

has the correct normalization. The positive-w paired Taylor identity
is

    phi(v+w)+phi(v-w)-2phi(v)
       =integral_(v-w)^(v+w) (w-|y-v|)phi''(y)dy.

Original evenness reduces the half-integral over signed marks to this
positive-w integral, so no factor two is missing. The possible
diagonal divergence of j_R at sigma=1 is logarithmic and locally
integrable in y and in the reference variable, uniformly in v.
All finite-R interchanges against finite F are therefore absolute.

The radial derivative of j_R is -K_(v,R). Since 0<=K_(v,R)<=K_v and
K_(v,R) increases to K_v, the differences of its values converge to
the differences of P_v. The same power/log ratio bound dominates
these renormalized differences for every R. Integrating the ratio
bound first in y and the reference variable, then against finite F,
gives a genuine integrable domination. Hence the integrated fluxes
converge in local L1. On the generator side the omitted large marks
are uniformly O(R^(-sigma)||phi||_infinity). The limit is therefore
the FULL original identity H''=L_a^*F, with no residual source.

## ARF4. Signed dyadic averages

For sigma<1 the global pointwise estimate gives

    R^(-1)integral_R^(2R)|h_v(y)|dy<=C R^(1-sigma)

uniformly in v. On a fixed compact departure set, the lower row bound
instead gives a negative signed mean at most
-c R^(1-sigma)+C_m. For sigma=1 the analogous uniform ABSOLUTE
mean is C(1+log R); its proof correctly integrates the negative
logarithmic singularity rather than bounding it pointwise. On a compact
departure set the signed mean is at most -lambda log R+C_m.

Because F is finite and nonzero, one can choose a compact head whose
mass is close enough to the total mass that its negative coefficient
dominates the uniform absolute coefficient times the remaining tail
mass. The resulting mean of H tends to negative infinity. Simultaneously,

    R^(-2)integral_R^(2R)|H(y)|dy -> 0.

This compact-head/small-tail argument is necessary: pointwise negative
divergence for each fixed v alone would not permit passing the sign
through an arbitrary finite measure with an unbounded support.

## ARF5. BV identity and contradiction without positivity of H

The distributional signs are

    H''+(y^2F)'/p+c_beta yF=0,
    J=H'+y^2F/p,       J'=-c_beta yF.

Thus J and then H have locally BV representatives. Their right limits
at zero are finite. With right-continuous representatives the exact
identity is

    H(y)=H_0+j_0y-c_beta yI(y)+d_beta M_2(y),

where I(y)=integral_(0,y]vF(dv), M_2(y)=integral_(0,y]v^2F(dv),
c_beta=(beta-2)/p and d_beta=(beta-3)/p. An atom at y contributes
exactly -y^2F{y}/p, and an atom at zero is annihilated by the angular
weights. These conventions match the distributional formula.

Since d_beta>=0 and M_2<=yI,

    H(y)/y<=H_0/y+j_0-I(y)/p.

RAE correctly does NOT assume H nonnegative. Its sublinear absolute
dyadic mean implies that the average of H(y)/y on [R,2R] tends to
zero. Averaging this inequality and using monotonicity of I bounds
I(R) uniformly. Thus I(infinity)<infinity. Dominated convergence with
respect to vF on the positive half-line gives M_2(y)/y->0.

The exact formula now gives a pointwise limit
H(y)/y=j_0-c_beta I(infinity)+o(1). Its dyadic average is zero, so the
constant is zero. Substitution yields

    H(y)=H_0+c_beta y[I(infinity)-I(y)]+d_beta M_2(y)>=H_0.

This contradicts the signed dyadic means tending to negative infinity.
The finite-measure angular exclusion follows.

## ARF6. Priority and remaining obligations

NAE supplies the inherited angular BV algebra and the complementary
sigma>1 positive-flux theorem. RAE's new contribution is the signed,
reference-averaged full-mark primitive and its negative dyadic-mean
argument at the lower orders.

At sigma<=1, a kinetic homogeneous degree beta>=3 is already at or
above Q=sigma+2. HDE's absolute incoming-jump argument therefore
already excludes that kinetic class. RAE does not relabel that
consequence as new, does not remove HDE's homogeneity assumptions,
and does not resolve the unrestricted source/communication problem.

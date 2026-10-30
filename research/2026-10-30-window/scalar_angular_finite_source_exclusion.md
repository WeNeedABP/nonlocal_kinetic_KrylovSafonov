# A signed-source extension of the low-order angular exclusion

Date: 2026-10-30. Author: /root/scalar_defect.
Status: complete auxiliary corollary; independent audit requested.
This is a signed-source identity in the exact angular equation. It
does not turn the original inhomogeneous kinetic occupation into an
angular stationary measure.

## AFS1. Statement with the critical source moment

Use RAE's generator, parameters and finite positive angular measure F:

    0<sigma<=1, p=1+sigma, beta>=3,
    lambda<=a(v,w)<=Lambda, a(v,w)=a(v,-w), F(R)<infinity.

Let S be a finite SIGNED Radon measure satisfying

    integral (1+|y|^sigma)|S|(dy)<infinity.           (AFS1.1)

Suppose, in distributions on R,

    L_a^*F+(1/p)(y^2F)'+((beta-2)/p)yF=S.           (AFS1.2)

Then F=0 and S=0. In particular a nonzero finite Gaussian source cannot
support such a finite positive angular profile at degree beta>=3.
The statement is not restricted to a positive source; its proof keeps
the total variation of the signed forcing.

All generator pairings with compact smooth tests are absolutely defined
as in RAE. The source moment is explicit. It is not supplied merely
by knowing that S has finite total mass.

## AFS2. Use the exact renormalized flux, without a new generator remainder

Read in full:
scalar_renormalized_angular_adjoint_all_orders.md (RAE),
03a7b6bf2967a41c6b9ab457accb72270e640022; independent audits
cutoff_audit_renormalized_angular_flux.md,
9cde09c338b37c05d2e95dd0bb63a6c32d3ddb8a, and
current_audit_renormalized_angular_flux.md,
bdd659bc6a7b3ad941431c8d823dae4a52dbe956.

Its averaged-reference renormalized flux H obeys H''=L_a^*F. If F is
nonzero, its exact estimates are

    (1/R^2) integral_R^(2R)|H(y)|dy ->0,             (AFS2.1)

and, for large R,

    (1/R) integral_R^(2R)H(y)dy
        <=-c_F R^(1-sigma)+C_F,       sigma<1,
        <=-c_F log R+C_F,             sigma=1.     (AFS2.2)

The constants c_F are strictly positive. These statements use only
finite F and the original two-sided even stable bounds. They do not
depend on the angular equation or on the forcing S.

## AFS3. Integrate the signed angular source exactly

Set c_beta=(beta-2)/p and d_beta=(beta-3)/p>=0. The equation gives

    J=H'+y^2F/p,        J'=S-c_beta yF.

Both J and H have locally BV representatives, by exactly the local
distribution argument in RAE5. Use their finite right limits H_0,j_0
at zero. For y>0 put

    I(y)=integral_(0,y]vF(dv),
    M_2(y)=integral_(0,y]v^2F(dv).

Integrating twice, with the same right-continuous atom conventions,
gives

    H(y)=H_0+j_0 y-c_beta y I(y)+d_beta M_2(y)
                              +integral_(0,y](y-s)S(ds).       (AFS3.1)

An atom of S at zero is incorporated in the jump of J there and its
right limit; it does not insert an extra term in (AFS3.1).

Using M_2(y)<=yI(y),

    H(y)/y <=H_0/y+j_0-I(y)/p+|S|((0,infinity)).    (AFS3.2)

Averaging over [R,2R], (AFS2.1) and monotonicity of I force
I(infinity)<infinity. Hence M_2(y)/y->0. Since S is finite,
dominated convergence also gives

    integral_(0,y](1-s/y)S(ds)->S((0,infinity)).

Therefore the pointwise limit of H(y)/y in (AFS3.1), and its zero
averaged limit in (AFS2.1), imply

    j_0=c_beta I(infinity)-S((0,infinity)).

The exact formula can now be rewritten as

    H(y)=H_0+c_beta y[I(infinity)-I(y)]+d_beta M_2(y)
                 -integral_(0,infinity)min(y,s)S(ds).           (AFS3.3)

The first two nonconstant F terms are nonnegative. The only possible
negative contribution besides H_0 is the explicitly displayed signed
source primitive.

## AFS4. The critical source moment is too small to pay the negative flux

For 0<sigma<1,

    min(y,s)/y^(1-sigma)<=s^sigma,

and for each fixed s the left side tends to zero as y tends to
infinity. The source moment in (AFS1.1) and dominated convergence give

    integral_(0,infinity)min(y,s)|S|(ds)
                                  =o(y^(1-sigma)).             (AFS4.1)

Consequently (AFS3.3) bounds H(y) below by H_0-o(y^(1-sigma)). Its
dyadic average cannot obey the strictly negative leading power in
(AFS2.2). When sigma=1, (AFS1.1) instead gives the uniform bound

    integral_(0,infinity)min(y,s)|S|(ds)
                            <=integral_0^infinity s|S|(ds).

Then H is bounded below, contradicting the negative logarithmic mean.
Thus F cannot be nonzero. Substituting F=0 in the distributional
equation gives S=0 on all of R, including any atom at zero.

The source moment is a substantive boundary condition: the generic
stable incoming tail |y|^(-1-sigma) has a logarithmically divergent
sigma moment. It cannot be discarded as an integrable forcing in this
argument. The result therefore does not contradict a compact positive
F whose own full generator has such a tail.

## AFS5. Exact remaining interface

GRS/CVR have a diffuse Gaussian velocity source, but their population
depends on physical time and position. AFS requires the displayed
stationary angular equation, including its precise degree and source
moment. No justified blow-up or coordinate reduction from that actual
population to (AFS1.2) has been produced here. In particular it is not
legitimate to substitute a merely measurable PSH graph into the angular
equation or to freeze an arbitrary time-dependent source.

This corollary supplies an exact signed-source exclusion IF that
interface can be derived. RCD's recent-cohort trace estimate remains
scale dependent, and the unrestricted kinetic Holder target remains
open.

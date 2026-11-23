# Exact material transfer to the negative-power obstacle

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **MDI37**.
Status: proved exact weighted variation identity, vanishing material
transfer, and a same-prior value gap. The aggregate full-source corollary
uses PCT and is restricted to `0<sigma<1`. The remaining complete
selected-current comparison is not proved.

## 1. Sources, scope, and shared input

Use NBO37 `4dbc1d752be9b8ad392dd9168024601c231a18cd` and PCT37
`8ca275181bd386407e3e4a48bbf925e8f26f324c`, with the root's complete
joint audit `980bcbe779c3451a548e81e3970ade7f37f61b3b`. Their exact
native input is NPP37 `2bc596e5b06553e3ab1baf0f64a43b0b44d136dd`,
audited at `b43ab0a11e0b2e36db4f191c85d87ea9e53f896c`, on the actual
VSL37 source law `2e9f66627ea66e4c359768e9340fdaa44491b746`, audited
at `a82520906316c53dc24b79808e63cf842ae925ea`. The actual deterministic
copy is DGI37 `332f359e6954bc7e5f8a635f168da36dcbecfbbf`, audited at
`319abc5b9ed85fb877ac8f9a1a01f18ec5c65ecd`.

The root proposed seeking an exact Fenchel/material identity instead
of differentiating a small contact integral. This author derived the
identity in sections 2-5. The frontier agent independently supplied
the useful value-gap comparison in section 6; that contribution is
credited explicitly. The additional same-source Bregman identity there
is recorded together with the comparison.

Fix p, alpha and the native classical fields as in NBO, with
`alpha>=max(3,Q)`. Work on a closed positive elapsed-time/observer-age
band. Use terminal free coordinates, so the material derivative Y is
the ordinary time derivative at a fixed free coordinate and the actual
forward marginal has derivative `L_q^*mu`. Its physical increments are
the original `L_t w_mark`, and q is the original even admissible row.
All statements are on the same fixed-stage positive-band scope as the
original Gaussian current. Variations can first be computed with the
usual common finite annuli and output cutoffs; the weighted identities
below then have their original current/distributional meaning. They
do not assert an unweighted global bound on a derivative of B.

At a slice write

    m=2/p, epsilon=p/(2-p), gamma=1-epsilon=2(1-p)/(2-p),
    v=u^alpha, g=v^m,
    P=K mu, A=K(g mu), R=A/P,
    B=K(R^(p-1)), J=K(R^p), C=gB,
    N=int P R^p=int C dmu,
    w=B^(-epsilon), pi=2v^(m-1)B, x=v/w=(pi/2)^epsilon.
                                                               (M1)

Use the uniform scalar a_p from NBO and set `h=a_p w-v>=0`.
It is constant in calendar time on the fixed band. The original
covariance contribution to N is denoted by Copy_N; for DGI it is

    Copy_N=-(p A_obs/2)(T-t)^(2/sigma-1)V_L<=0.          (M2)

Here A_obs is the fixed observer scale, not the colored output A.

## 2. An exact finite-variation identity

For a variation of the kernel at fixed mu,v define

    K_1=int R^(p-1) delta K(g mu),
    K_0=int R^p delta K(mu).

The covariance variation of the original optimized value is exactly
`delta_K N=p K_1+(1-p)K_0`. For simultaneous variations of mu and v,
differentiating `B=K R^(p-1)` and using Fubini gives

    int g delta B dmu
      =(p-1){int(C-J)delta mu+(1/p)int pi delta v dmu}
                                      +delta_K N.       (M3)

To check the coefficients directly, the output variation is
`delta[R^(p-1)]=(p-1)R^(p-2)delta R`; hence its integral against A
is `(p-1)[int R^(p-1)delta A-int R^p delta P]`.
The field contribution to the bracket is
`m int v^(m-1)B delta v=(1/p)int pi delta v`.
The two kernel terms combine as
`K_1+(p-1)(K_1-K_0)=pK_1+(1-p)K_0`. This retains the complete old
covariance adaptation, not just one frozen kernel derivative.

Since `pi x delta w=-2epsilon g delta B`, M3 gives the exact material
identity on the actual law

    int pi x Yw dmu
       =gamma int pi Yv dmu
          +2epsilon(1-p)int L_q(C-J)dmu
          -2epsilon Copy_N.                            (M4)

The old test variation has not been set to zero after a source weight
was inserted. It is included explicitly through M3. An equivalent
identity for the complete original value is

    N'=int L_q J dmu
             +gamma^(-1)int pi x Yw dmu
             +Copy_N/(1-p).                            (M5)

Indeed the original derivative is
`N'=int[(1-p)L_qJ+pL_qC]dmu+int piYv dmu+Copy_N`;
substituting M4 cancels the two `p L_qC` terms exactly.

## 3. A full-stable lower bound for the auxiliary physical term

For fixed native fields and `Gamma=p Sigma`,

    int L_q(C-J)dmu >=-C_stage M p^(-sigma/2).           (M6)

This bound includes all marks. The J part is immediate from
`0<=R^p<=1`: Gaussian L1 derivative bounds give
`|delta_w^2J|<=C min(|w|^2/p,1)` in the physical direction, with
fixed covariance-band constants. Thus `|L_qJ|<=C_stage p^(-sigma/2)`.

For the C part use `log C=k log u+log B` at an active source.
On a velocity ball of radius `c_stage u(z)`, the fixed native
derivatives and Gaussian log semiconvexity give

    D_(physical)^2 log C >=-C_stage[p u(z)^2]^(-1) I.    (M7)

Both neighboring features stay positive there. Arithmetic-geometric
mean applied to the two exponential receiving ratios therefore yields

    [delta_w^2 C(z)]_-
       <=2C(z) min(C_stage |w|^2/[p u(z)^2],1).          (M8)

For marks outside that local ball, nonnegativity of C at every receiver
gives the same bound after enlarging the constant so that the minimum
equals one. Thus M8 is global, including receivers outside the cap
support. Stable integration costs

    [L_q C(z)]_- <=C_stage C(z)p^(-sigma/2)u(z)^(-sigma).

Since `C=pi u^alpha/2`, alpha>=3>sigma and `int pi<=2M`,

    int C u^(-sigma)dmu<=M.                            (M9)

This proves M6. At zero sending feature the negative part is zero.
At fixed p the field C is supported in the fixed cap compact and has
the required bounded classical physical derivatives; hence these are
ordinary full-tail integrals. The estimate is uniform in p despite
not bounding an isolated positive receiving term uniformly.

## 4. A vanishing weighted material contact error

The polynomial price bound also gives

    int pi |x-1|dmu<=C M p[1+log(1/p)].                 (M10)

For `pi/2<=1` use `y(1-y^epsilon)<=epsilon y|log y|
<=epsilon/e`; for `pi/2>=1` use the uniform upper bound on x together
with `int pi<=2M`. The fixed-stage quantities Yv and L_qv are bounded
uniformly over the admissible rows; the latter follows from the fixed
bounded velocity Hessian, bounded v and the full stable tails.

Multiply M4 by a_p and subtract `int pi x Yv`. Since
`a_p gamma-1=O(p[1+log(1/p)])`, M6 and M10 imply

    int pi x Yh dmu
      >=-C_stage M{p^(1-sigma/2)+p[1+log(1/p)]}
                                      -2a_p epsilon Copy_N. (M11)

This is a lower bound for a SIGNED weighted material integral, not a
bound for the integral of its pointwise negative part. It follows from
the exact variation formula, not by differentiating NBO's small contact
gap. It is valid for every fixed `0<sigma<2` in the stated fixed-stage
positive-band scope. The last term is nonnegative for DGI, but it must
retain its literal coefficient if combined with another current.

## 5. Aggregate full-source transfer below order one

For `0<sigma<1`, PCT applies to the same gap h. Since `0<=x<=a_p`,

    int pi x L_q h dmu
         >=-a_p int pi[L_qh]_-dmu
         >=-C_stage M{p[1+log(1/p)]}^(1-sigma/2).        (M12)

Combining M11-M12, using the bounded fixed-stage `A_qv=Yv+L_qv`
and M10 once more, gives

    a_p int pi x A_qw dmu
       >=int pi A_qv dmu
          -C_stage M{p[1+log(1/p)]}^(1-sigma/2)
                                      -2a_p epsilon Copy_N. (M13)

The actual VSL source can now be inserted on the right, with its
original scalar forcing, full J_v and retained chain birth. For example
its one-slot form yields

    a_p int pi x A_qw dmu
       >=-2M(alpha C_cap/H+eta)
          +delta_v int pi J_v dmu+rho_v int pi B_alpha dmu
          -C_stage M{p[1+log(1/p)]}^(1-sigma/2)
                                      -2a_p epsilon Copy_N. (M14)

This is an AGGREGATE source transfer with the displayed original
Euler weight pi x. It is not a pointwise source inequality for w, a
new raw selector, or an assertion that w's own optimized material
price equals pi x. The exact copy correction is not an extra reserve
available to spend independently. All statements may be integrated
over the fixed positive calendar band with the same uniform constants.

## 6. Same-prior value and source Bregman gaps

The following useful comparison was supplied by `/root/proof_frontier`.
Keep the exact old output decision for N(v). Evaluating the same
variational objective at feature w gives

    N(w)<=p int w dmu+(1-p)N(v),                        (M15)

because `B w^m=w`. No new physical law is used; this is a same-slice
variational upper bound. The functional is monotone in its nonnegative
feature and homogeneous of degree two. Since `a_p w>=v`,

    0<=N(a_p w)-N(v)
       <=(a_p^2-1)N(v)+a_p^2 p M
       <=C M p[1+log(1/p)].                            (M16)

The same calculation records an exact nonnegative same-source power
Bregman gap. With `D_m(a,b)=a^m-b^m-m b^(m-1)(a-b)`,

    p int B D_m(w,v)dmu
       =p[int w dmu-N(v)]-int pi(w-v)dmu
       <=C M p[1+log(1/p)].                            (M17)

The final inequality is NBO's actual price-weighted contact bound.
This Bregman is at the same source; it is not a payment of an arbitrary
receiving shift. M16 likewise does not license differentiating the
value gap or replacing the original fixed-power baseline by `int w^2`.

## 7. Remaining complete-current issue

M4-M14 give a finite-p material/current transfer with all old weights
and the actual covariance term retained. They do not remove SMR/GMC's
critical posterior row difference or prove that the residual paired
mean is paid by raw selected optimality. In particular, substituting
M4 into the original derivative is an exact rearrangement, not a
positive-current theorem. A complete proof still needs that additional
signed allocation on the same actual law.

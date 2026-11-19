# Quadratic focus penalty: the remaining zero-age shear term

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **QAF32**, version 1.
Status: exact parameter/source audit. The positive-age barrier geometry
survives the modification, but a general zero-age sharp pair still has
a linear focus-shift entrance debit.

This continues FAN32, blob
`d35eba7d6717aad0fd4777f29a44164e2650a58b`, and ASP32, blob
`1211c856d499960e5451894792acd9ef0f87d464`. Their complete statements
were read. TBS32, blob `805d311ff023252a3e10cafc36f35854335ac514`,
records the related time-buffered shear issue. No new PDE normalization
is assumed here.

## 1. The modified denominator and the valid positive-age sign

Put k=1+sigma, N=8, and

    D(tau)=[|zeta|^N+A^N|xi+tau zeta|^(N/k)]^(1/N),
    a=tau/D(tau)^sigma,
    F(tau)=D(tau)^alpha [1+(a/epsilon)^2]^(beta/2),
    alpha/k<beta<alpha/sigma.

The new age penalty has zero first derivative at a=0. It retains kinetic
homogeneity of degree alpha. The age-selection proof in FAN32 also
persists: apply its elementary monotonicity argument to x^2, with
exponents beta/2 and alpha/(2k). The sufficient exclusion condition for
a>=epsilon becomes

    C A^(-alpha)+C epsilon^(alpha/k)<2^(beta/2)-1.

Now suppose an exact sharp normalization has selected a POSITIVE focus
age a_0 and unit focused radius. Hold the physical focus fixed, so
tau=a_0-t. In the relative ballistic chart D is invariant under free
transport. After the same fixed inner flattening as FAN32, the
material derivative of the unnormalized majorant is

    T F=- beta tau F/[epsilon^2 D^(2sigma)+tau^2]<=0.  (QAF1)

Moreover its logarithmic radial derivative is at least
`(alpha-sigma beta)/D>0`. Thus the flattening remains a majorant.
When 0<=tau<=a_0<=epsilon and A^k epsilon<=1, its velocity derivative
and full stable-action estimates have the same O(alpha) scale as in
FAN32. The potentially large negative material derivative does not
spoil an UPPER original-source inequality. It should not be silently
replaced by a two-sided O(alpha) derivative bound.

These checks support the positive-age part of the proposed mechanism.
They do not force a_0>0.

## 2. Exact expansion at a general zero-age pair

Normalize D(0)=1 and set

    p=|zeta|,      q=A|xi|^(1/k),     p^N+q^N=1.

If xi is nonzero, direct differentiation gives

    F'(0)/alpha
      =(A^N/k)|xi|^(N/k-2)(xi.zeta)
      =(A^k/k)q^(N-k) p cos(angle(xi,zeta)).          (QAF2)

The age penalty contributes zero to this derivative, but the sheared
distance generally does not. Therefore, at fixed alpha,A,epsilon and
this fixed pair,

    [F(h)-1]/(alpha h)
        ->(A^k/k)q^(N-k)p cos(angle(xi,zeta))
                                      as h decreases to zero. (QAF3)

This is the normalized entrance cost per unit physical time. Dividing
by a genuine receiving cohort of mass comparable to h retains the
same coefficient, with its actual mass constant. The quadratic age
penalty has not removed this term.

If the pair/age quotient is maximized at the boundary tau=0, its
numerator is independent of tau. The boundary optimality condition is

                         F'(0)>=0.                  (QAF4)

It gives the NONNEGATIVE sign in QAF2, not equality or a favorable
negative sign. Swapping the two anchors changes both xi and zeta by a
minus sign and does not change their dot product.

## 3. The special cases in which the new repair does work

For an exact same-position pair xi=0, one has p=1 and

    D(h)^alpha=[1+A^N h^(N/k)]^(alpha/N).

Consequently

    [F(h)-1]/alpha
       =(beta/(2alpha))h^2/epsilon^2
          +(1/N)A^N h^(N/k)
            +o_(fixed parameters)(h^2+h^(N/k)).       (QAF5)

Since N/k>2, both terms divided by h vanish. This is a real improvement
over FAN32's linear age penalty for an EXACT velocity-only pair.

If xi is nonzero but xi.zeta=0, QAF2 also vanishes and a fixed-parameter
quadratic remainder is available. Its coefficient includes the spatial
Hessian factor `A^N |xi|^(N/k-2)|zeta|^2` and the age-penalty coefficient;
one must retain them when choosing h. Again the debit divided by h tends
to zero at fixed parameters. Neither special case follows merely from
a small upper bound on q.

## 4. What the existing anisotropic sharp-pair estimate supplies

At zero age the same comparison as ASP32 gives

    q^(N-alpha)<=(NC/alpha)A^(-alpha).                (QAF6)

Inserting that certificate into the coefficient in QAF2 produces the
A power

                  k-alpha(N-k)/(N-alpha)>0           (QAF7)

for the small alpha regime. Thus the currently proved q-smallness
estimate does not certify a structural bound, much less a vanishing
bound, for the normalized linear debit. This is a limitation of the
available estimate, not a lower bound on every actual sharp pair.

The parameters may force q below a prescribed small number, but
making A larger simultaneously multiplies the shear coefficient by
A^k. The full product in QAF2 must be paid. Its angular factor cannot
be discarded without an additional selection or PDE argument.

## 5. Exact remaining zero-age obligation

The quadratic penalty successfully removes the linear AGE-PENALTY
cost. For a general sharp pair it leaves the linear SHEAR-NORM cost.
A completed zero-age repair must therefore supply one of the following
genuine pieces of information: an exact same-position or orthogonal
sharp pair; a sufficiently strong bound on the actual product in
QAF2; or a source/receiver ledger that pays that product with its real
sign. No such statement is proved by the denominator modification
alone.

The positive-age source geometry in Section 1, and the exact
same-position expansion in QAF5, remain useful. This audit does not
rule out a normalization using an additional common-offset or original
PDE constraint; it identifies the term that such a constraint must
actually address.

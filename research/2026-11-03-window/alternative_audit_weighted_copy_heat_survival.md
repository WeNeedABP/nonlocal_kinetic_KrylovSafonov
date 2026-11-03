# Independent audit of weighted copy-heat survival

Date: 3 November 2026. Auditor: `/root/alternative_mechanism`.

**Verdict: NO_GAP_FOUND in the stated conservative-population scope.**
The complete frozen target is `root_weighted_copy_heat_survival.md`,
`32fdc940d4f9d090039d753194ae55e89bd78d10` (WHS).
GWT's information/source bounds were derived here and independently
audited in `e0fac92bb27386bd8051f8a10283fc0304e1742c`.
NPA was read completely during the immediately preceding LCB audit;
the LCA scope is retained exactly as cited by WHS.

For `d_R=E_R-E`, the copy-heat difference is `-d_z d_R`.
Integration by parts against a nonnegative decreasing weight gives

    int v(H_R-H)
      =v(z0)d_R(z0)-v(Hc)d_R(Hc)+int v' d_R.

Both copy faces have the correct signs. The absolute bound is
`sup|d_R|` times
`v(z0)+v(Hc)+v(z0)-v(Hc)=2v(z0)<=2`. Thus GWT's information
deletion estimate proves WHS2 uniformly over every positive
lower copy floor and every copy intensity. Positive-copy
information is continuous, so endpoint atoms cause no hidden
term. The Stieltjes extension to decreasing BV weights is
valid with the same variation calculation. Integrating against
`0<=omega<=1` adds at most the finite physical-time factor.

The genuine colored source coefficient is
`(2b-b^2)xi_1-b^2 xi_0`; each component coefficient has absolute
value at most one. Convolution cannot increase source total
variation. Therefore its rectangle contribution is bounded
by the actual source variation times the copy interval length,
exactly as in WHS3. No source is discarded in deriving this bound.

It follows directly that any established positive heat limit
for the SAME original conservative population survives the
weighted comparison with an error `O(R^(-sigma))`. Subtracting
only the genuine weight source changes it by another such
error. Choosing `R` fixed and sufficiently large before the
already proved sharp/copy limits is legitimate; neither a
new joint limit nor a favorable sign for the source is inferred.

The qualification about the same population is material:
a killed NPA population has its own true death source and may
not be inserted into the conservative WHS3 source calculation
without that additional measure. WHS explicitly keeps the
conservative scope and the death-source caveat. Its invocation
of a cited heat limit is conditional on that limit's exact
population, parameter order and face convention.

Thus the near-identity weighted law and its small spatial
source cannot alone erase the known positive copy heat.
This is a specific obstruction for the present reduction,
not a claim that every research route fails or a counterexample
to the unrestricted target.

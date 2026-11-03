# Positive copy heat survives the near-identity weighted population

Date: 3 November 2026. Author: /root.
Status: direct consequence of GWT's uniform information comparison
and the already audited LCA heat limit; independent audit requested.
Abbreviation: WHS.

This closes one final possible shortcut in the proposed next interface.
GWT's small true spatial source cannot by itself cancel the surviving
positive copy heat. A successful new identity would have to use a
further signed term or replace the reduction.

## 1. Exact scope and energy comparison

Use GWT's conservative original population, bounded initial velocity,
fixed m>=max(1,(d+sigma)/2), and

    w_R(v)=(1+|v|^2/R^2)^(-m),       R>=1.

The original row and immutable color are unchanged. At positive copy
time z let E(t,z) and E_R(t,z) be the original and weighted binary
perspective information. GWT13--14 give

    sup_(t,z>0) |E_R(t,z)-E(t,z)| <= C R^(-sigma).          (WHS1)

The constant has the exact bounded-initial and finite-horizon scope
stated there. No uniform structural rate is asserted for arbitrary
initial laws.

For either fixed physical population the independent spatial-copy
semigroup decreases this convex information. Define its nonnegative
copy-heat measure by

    H=-d_z E,             H_R=-d_z E_R.

At positive copy time these agree with the usual copy derivatives
where that notation is justified; the measure formulation suffices.
For each 0<z0<Hc and every nonnegative decreasing C1 weight v with
0<=v<=1, integration by parts gives, with d_R=E_R-E,

    int_[z0,Hc] v(H_R-H)
       =v(z0)d_R(z0)-v(Hc)d_R(Hc)
                           +int_[z0,Hc] v'(z)d_R(z)dz.

Its absolute value is bounded by

    C R^(-sigma)[v(z0)+v(Hc)+v(z0)-v(Hc)]
                           <=2C R^(-sigma).               (WHS2)

This retains both copy faces. Integrating against any physical
weight 0<=omega(t)<=1 over [0,T] gives the same estimate with
factor T, UNIFORMLY in the lower copy floor and copy intensity.
The formula also extends to decreasing BV weights using their
Stieltjes derivative.

## 2. The genuine physical source is too small to erase this quantity

GWT's exact two-color spatial source xi_R satisfies

    sum_i ||xi_R,i|| <= C T R^(-sigma).

The perspective source coefficient has absolute value at most one
on each color component. Therefore its rectangle contribution on
copy interval length at most Hc is at most

    C Hc T R^(-sigma).                                    (WHS3)

This is a source bound, not permission to remove the source. It
applies to the conservative weighted population. Genuine killing
would add its separately retained true death measure.

In any of LCA/NPA's stated diagonals for which the ORIGINAL integrated
positive copy heat has limit L>0, WHS2 implies

    liminf integrated weighted copy heat >= L-C T R^(-sigma).

Combining WHS3, any subtraction using only this genuine weight source
still leaves at least

    L-C_(T,Hc) R^(-sigma).                                (WHS4)

Choose R fixed and large enough before taking the indicated sharp/copy
limits, then let R increase. The positive limit survives. The statement
is conditional only on the already proved LCA/NPA limit in its exact
scope and order; it does not invent a new joint limit.

For example the conservative balanced sharp case with unit copy
weight has the original lower-face to coarse-face gap 1/4 times
the retained physical-time weight. Whenever that LCA/NPA boundary
limit is invoked, the weighted gap differs by O(R^(-sigma)), not
by an order-one favorable correction. For exponential copy weights,
WHS2 applies directly with those weights and the corresponding LCA
limit, including all faces.

## 3. What this establishes and what remains

GWT aligns strong spatial trace, covariance and a small spatial source
on one actual positive population. WHS shows that passing to that
population DOES NOT remove the known positive-heat obstruction.
Its signed full-current transfer already suggested this; WHS records
the direct uniform heat calculation and source-size comparison.

This does not refute an unknown inequality involving another signed
quantity, prove that every possible method fails, or provide a target
counterexample. The next concrete action is to identify a genuinely
new signed term in the full original-law information balance, or
control PGC's signed additive-reference generator defect. Repeating
small physical-work or small weight-source estimates alone cannot
close the present heat-based reduction.

## Exact dependencies

- GWT: alternative_global_weighted_near_endpoint_spatial_trace.md,
  71c5ee4c20b245b733a50c9ddab46e461b3755ba; independent audit
  e0fac92bb27386bd8051f8a10283fc0304e1742c.
- LCA: root_large_copy_current_asymptotic.md,
  a65d9e5a73d3e7e3f0c0fa7614578907adf795ec.
- NPA: pairing_natural_copy_floor_absolute_work.md,
  0e95e985f98ccb0a85dc43c7c7c321eccefbf545; independent audit
  38fac5ce4c38d35e69372d7aab2c0a095b1c352f.

The exact unrestricted target remains unresolved.

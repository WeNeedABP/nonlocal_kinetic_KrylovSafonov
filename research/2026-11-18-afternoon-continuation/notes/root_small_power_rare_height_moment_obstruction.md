# RHM30 — A rare-height test for a vanishing entropy-power shortcut

Date: 2026-11-18. Status: exact auxiliary moment counterexample.
This tests only what follows from an ordinary input-height first moment
and a small weighted input flag. It is not an actual kinetic field,
clock, law, or counterexample to the target.

The proposed shortcut was to send the minority entropy exponent p to
zero after the classical and alpha limits, hoping that the factor p in
the native current would force its high-height contribution to vanish.
The following finite experiment shows why the existing first-moment
and input-mass bounds alone do not justify that step.

## 1. Fixed higher-power loss and exact populations

Fix m>=2 and c,L>0, and use the dimensionless loss

  P(y)=y/c+(y/L)^m,    g(y)=exp[-P(y)].

Let p tend to zero through positive values, and put

  y_p=L p^(-1/m),    b_p=1/y_p.

Take p small enough that 0<b_p<1. There are two latent sites A and B.
The majority population has mass one at A and height zero. The minority
population has mass b_p at A with height y_p and mass 1-b_p at B with
height zero. Heights here mean h/alpha; alpha cancels from the example.

The ordinary input-height means are exactly

  integral y dmu_0=0,    integral y dmu_1=b_p y_p=1.

The minority's high-height input probability tends to zero. Its
weighted mass is

  z_p=b_p exp[-P(y_p)]
     =L^(-1) p^(1/m) exp[-1/p-(L/c)p^(-1/m)].

In particular z_p tends to zero faster than every positive power of p.
Both total weighted color masses tend to one.

## 2. Exact first variation under the identity observation

Under the identity observation, the two observed populations are

  Q_0=(1,0),    Q_1=(z_p,1-b_p).

For F=Q_0^(1-p) Q_1^p the total risk is

  E_p=z_p^p
     =exp[-1-(L/c)p^(1-1/m)+(p/m)log p-p log L]
     -> exp(-1).

The actual minority optimized first variation at A is C_1(A)=F(A)/Q_1(A).
Consequently

  integral_{high height} nu_1 C_1=E_p,
  p integral nu_1 C_1 P(y)=p P(y_p) E_p -> exp(-1).

Thus the positive input-flag estimate z_p^p is sharp here. A vanishing
input flag and a bounded ordinary height mean leave a nonvanishing
first-variation-weighted height entropy. The prefactor p is exactly
cancelled by the height logarithm of order 1/p.

## 3. Strictly positive observation, with the same conclusion

No zero output density is essential. Replace the identity by the common
two-site Markov channel

  K_p=[[1-tau_p,tau_p],[tau_p,1-tau_p]],
  tau_p=exp(-p^(-2)).

Every channel entry and every observed density is now positive. Since
tau_p/z_p tends to zero, at output A one has

  Q_0(A)=1+o(1),    Q_1(A)=z_p[1+o(1)],
  F(A)=z_p^p[1+o(1)] -> exp(-1).

The risk at B is at most tau_p^(1-p), up to a bounded factor, and tends
to zero. Backprojection to the rare native input gives

  z_p C_1(A)
    =z_p[(1-tau_p)F(A)/Q_1(A)+tau_p F(B)/Q_1(B)]
    =F(A)[1+o(1)] -> exp(-1).

Multiplying by pP(y_p), which tends to one, preserves the nonzero limit.
All first variations in this positive version are finite. The same
native flag and the same full-population optimized dual are used.

## 4. Exact scope for continuation

This example refutes an o(1)-in-p estimate for the displayed weighted
height entropy based only on bounded input-height means, vanishing
weighted flag mass and positive weighted color floors. It explains why
the fixed-p order in HPC/OAC/FAL cannot be silently changed.

For example, a c^(-p) input-flag payment becomes small only when
p log c tends to infinity. This must be checked against all cutoff,
horizon and initial-mass dependencies before using p as a new small
parameter.

The two-site experiment does not impose complementary heights at one
physical phase, a kinetic Gaussian geometry, an actual curvature clock,
or future PDE evolution. Those additional constraints may supply a
stronger theorem, but they are not consequences of the moment bounds
tested here. No native-minus-copy or target counterexample is claimed.

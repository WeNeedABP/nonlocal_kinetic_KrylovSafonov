# Pathwise resolvent averaging and uniform fixed-label Fourier bounds

Date: 2026-11-01. Author: `/root`.
Status: complete strengthening of RTA; independent audit requested.
The result keeps the stochastic integral in the same resolvent identity.
It does not assert a density or control a time-dependent family of labels
without an additional argument.

## RPO1. Statement

Use precisely the actual-law, positive-time strip, and amplitude hypotheses
of `root_temporal_resolvent_fourier_averaging.md` (RTA). Its exponent is
`delta=(1/2-q)/(1+sigma)>0`. For every deterministic temporal b in L2,
unit spatial direction n, and k>=1,

    || integral b(t) F(t,X_t,V_t) exp(i k n.X_t)dt ||_(L2(P))
                                      <=C_F k^(-delta)||b||_2. (RPO1)

The constant is independent of the measurable actual row and of b's
oscillation. This is a pathwise oscillatory-integral bound in mean square,
stronger than the mean-characteristic estimate RTA3.

By Hilbert-space duality it is equivalent to the uniform fixed-label bound

    || E[G F(t,X_t,V_t) exp(i k n.X_t)] ||_(L2(dt))
                                      <=C_F k^(-delta)||G||_(L2(P))
                                                               (RPO2)

for EVERY fixed square-integrable random variable G. It can depend on
the full future path or other randomness in the original filtered space;
it need not be smooth, independent of the law, or a current-state test.
The bound is uniform even when G is chosen separately for each k.

For example, if `M_t=E[G|F_t]` is a Doob label martingale and F is an
adapted deterministic current-state amplitude, tower property replaces
G by M_t inside RPO2. Thus this yields a Fourier bound for actual label-
colored occupation without differentiating the label or its spatial
representative. This is a fixed random label, not an arbitrary moving
family `G_t`.

## RPO2. The drift estimates already hold in L2 of the path law

First take smooth compact temporal b. Use the same A, mu, L, D and test
Phi as RTA3--4:

    Phi=F exp(i k n.x) A(t,n.v),
    D=k^(-gamma)mu^(gamma-1)||b||_2,  L=k/mu>=1.

The trace calculation and exact time Plancherel identity give

    ||A(t,n.V_t)||_(L2(dt dP))<=C D.

The second-difference argument in RTA10 is an L2(dt dP) argument before
any final time integration. Minkowski in the mark variable consequently
gives the stronger intermediate estimate

    ||L_K Phi(t,X_t,V_t)||_(L2(dt dP))<=C_F D L^sigma. (RPO3)

All relevant terms are supported on the fixed time support of F. Thus
Cauchy--Schwarz in time bounds the L2(P) norm of each integrated drift
by the corresponding time-path L2 norm times a fixed strip constant.
Using `T Phi=exp(i k n.x)[F b-mu F A+(T F)A]`, the nonmartingale
terms other than the desired oscillatory integral cost

    C_F[mu+1+L^sigma]D.                              (RPO4)

No kernel coefficient is differentiated in (RPO3).

## RPO3. The first-difference trace pays the stochastic integral

The localized Ito formula for Phi contains the compensated actual
physical-jump martingale N. Its predictable square bracket has density

    integral |Phi(t,X_t,V_(t-)+w)-Phi(t,X_t,V_(t-))|^2 K_t(w)dw.

There is no continuous martingale contribution. F and A have bounded
velocity derivatives for the fixed smooth b, so the small-jump integral
and the large-jump integral are square integrable. The sharper uniform
bound follows from the same translated Frostman trace as in RTA.

The first difference of F A has time-path L2 norm bounded both by
`C_F D` and by `C_F |w| D(1+L)`. The latter uses the first directional
derivative and the bounds for A,A' in RTA8; the correlated X argument
is treated only by the uniform velocity bounds on F and its derivative.
Since L>=1, integration against the actual stable upper row yields

    E [N]_end
      <=C_F D^2 integral min(1,L^2|w|^2)|w|^(-d-sigma)dw
      <=C_F D^2 L^sigma.                            (RPO5)

The martingale isometry therefore gives

    ||N_end||_(L2(P))<=C_F D L^(sigma/2).            (RPO6)

This retains the actual predictable row, including all its possible
response to previous jumps. Conditional independence is not used.
Localized formulas pass to the whole finite strip in L2 using these
bracket and drift bounds and the bounded compact-in-time test.

## RPO4. Balance, density, and the label adjoint

Phi vanishes at the two time endpoints. Its exact Ito identity expresses
the desired integral in RPO1 as the three drifts in RPO4 and the
martingale in RPO6, with irrelevant signs. Hence its L2(P) norm is at most

    C_F[mu+1+L^sigma+L^(sigma/2)]D.

Choose `mu=k^(sigma/(1+sigma))`, so `L^sigma=mu>=1`. This becomes
`C_F k^(-delta)||b||_2`, proving RPO1 for smooth b. The elementary bound
by `||F||_infinity sqrt(|I|)||b||_2` makes the time integral a continuous
map from L2 time to L2 path probability; density extends the sharp bound
to every L2 b.

For fixed G in L2(P), Cauchy--Schwarz gives

    |integral b(t) E[G F(t,X_t,V_t)exp(i k n.X_t)]dt|
          <=||G||_2 C_F k^(-delta)||b||_2.

Ordinary temporal L2 duality proves RPO2. Complex conjugates can be put
in either factor under the usual complex Hilbert convention; the norm
statement is unchanged. No regular conditional density is involved.

## RPO5. Exact scope for the research bottleneck

RPO2 permits one fixed future/path label and its whole Doob martingale.
It does not permit selecting a separate random label at each t inside
the norm merely from this adjoint argument. For the moving source and
selected-clock experiment, MSF's earlier-anchor construction remains
the mechanism that makes the displayed time-dependent labels known.

The label statement is an OPERATOR norm, not a Hilbert--Schmidt norm.
For a label with at most m values, summing RPO2 over its normalized
indicator functions gives the bound `C_F sqrt(m) k^(-delta)` for the
L2(time,label) conditional Fourier norm. No dimension-free version for
an arbitrary infinite label follows from RPO2. CFA/MSF obtain their
specific stronger conditional statements from preserved actual
compensators, rather than from this abstract adjoint bound.

These estimates control Fourier oscillations and can pay label weights
that would otherwise require derivative bounds. Their exponent remains
too small to give a spatial L2 density by frequency integration. They
do not compare exact conditional endpoint laws in total variation,
bound raw mutual information, or transfer a Borel decoder through noise.
JFG/CIS at one terminal time and the surviving positive-time gate are
fully compatible with RPO1--2. The unrestricted target remains open.

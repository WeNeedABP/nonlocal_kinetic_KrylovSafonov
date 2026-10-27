# Arbitrarily refreshed phase banks have small original receiving occupation

Date: 2026-10-27. Author: `/root/direct_hitting`.
Status: complete auxiliary theorem, author checked; independent review
requested. This is an actual-law restriction on a specified decoder
architecture. It is not a general projected-overlap theorem.

The new observation is that SR0.1 controls the time integral of the
ABSOLUTE VALUE of each instantaneous spatial Fourier coefficient.
Consequently MCO's second-moment argument permits arbitrary measurable
time phases, and FBE permits arbitrary measurable time/velocity phases.
No derivative of those phases and no bound on their refresh count is
needed. A countably selectable fixed lacunary frequency bank is allowed.

Complete sources read in their stated scopes:

- `shell_response_20261026.md`,
  `83949794a42407a05b5837b323d3658507410629` (SR0/SR8), with the full
  reviews `shell_response_fresh_audit_20261026.md`,
  `00b51597b7872dbbdb972db79e83223f63f031f7`, and
  `shell_response_parent_audit_20261026.md`,
  `92382b58536c7d72d8cbcfd29402f72711325312`;
- `spatial_majority_code_occupation_bound_20261026b.md`,
  `b5a5796fbb593969bec8b6c846eb99c8d9e76035` (MCO);
- `future_focus_bank_velocity_energy_20261026b.md`,
  `3ca34dbb847eeac82f61e13ae52f60699845114b` (FBE).

## DPM1. Actual process and deterministic phase bank

Let (X_t,V_t) be any existing actual d-dimensional full-class kinetic
process admitted by SR0, stopped at zeta<=T. In particular its velocity
is a pure-jump semimartingale with zero symmetric-truncation drift,
no continuous martingale part, and a predictable even jump density
between lambda and Lambda times |j|^(-d-sigma). Assume |V_0|<=R_0.
SCI's actual full-stable finite-remainder approximants are examples.
The sign of spatial transport is immaterial after reflection.

Write

\[
 m_\xi(t)=\mathbb E[\mathbf1_{t<\zeta}e^{i\xi\cdot X_t}].
\]

For structural eta>0, SR0 gives

\[
       \int_0^T|m_\xi(t)|\,dt\le C|\xi|^{-\eta},
                    \qquad \xi\ne0.                       \tag{DPM1.1}
\]

The |xi|>=1 statement is SR0.1; the trivial bound T extends it to
0<|xi|<1 after enlarging C. Constants may depend on T and R_0 as well
as the structural parameters. No spatial density is assumed.

Fix a finite or countable deterministic frequency bank
xi_j in R^d satisfying

\[
       |\xi_1|\ge\Omega>0,\qquad
       |\xi_{j+1}|\ge2|\xi_j|.                            \tag{DPM1.2}
\]

Directions can vary arbitrarily. For each j let a_j(t,v) take values
in {0,1}, and let theta_j(t,v) be any real-valued Borel function.
They may oscillate or switch arbitrarily rapidly in time and may
depend arbitrarily on receiving velocity. They do NOT depend on
position or on a sampled path. Put

\[
 n(t,v)=\sum_j a_j(t,v),\qquad
 S(t,x,v)=-\sum_j a_j(t,v)
                         \cos(\xi_j\cdot x+\theta_j(t,v)). \tag{DPM1.3}
\]

Assume n(t,v) is finite wherever the decoder is used. Fix an integer
N>=1 and b>0. Let g take values in [0,1] and be any measurable decoder
supported on

\[
       \{(t,x,v):n(t,v)\ge N,\ S(t,x,v)>b\,n(t,v)\}.       \tag{DPM1.4}
\]

Set g=0 elsewhere. Values of b>=1 make the support empty; the
nontrivial case is 0<b<1. The decoder may use additional measurable
choices inside that support. Its spatial support restriction is the
only property used below.

## DPM2. Receiver occupation, with no refresh-count cost

For every fixed receiving velocity u,

\[
 \mathbb E\int_0^\zeta g(t,X_t,u)^2\,dt
       \le {\mathbb E\zeta\over2b^2N}
                    +{C_b\Omega^{-\eta}\over N^2}.         \tag{DPM2.1}
\]

The bound is uniform in u, in all phase functions and selections,
and in the number of their time changes. In particular, for any
fixed probability density H(u),

\[
 B_g:=\mathbb E\int_0^\zeta\!\int H(u)g(t,X_t,u)^2\,du\,dt
       \le {\mathbb E\zeta\over2b^2N}
                    +{C_b\Omega^{-\eta}\over N^2}.         \tag{DPM2.2}
\]

H need not have bounded support for this Fourier assertion alone.

### Proof

Fix u. At times where n(t,u)>=N, the square of the normalized score
dominates b^2 g^2. Expand

\[
 \left({S(t,x,u)\over n(t,u)}\right)^2.
\]

The diagonal constant term is exactly 1/[2n(t,u)], bounded by 1/(2N).
The other diagonal terms have frequencies 2xi_j. Each off-diagonal
pair contributes the two frequencies xi_j-xi_i and xi_j+xi_i.
All their coefficients, including the arbitrary phases and the
selection factors a_i a_j/n^2, are deterministic measurable functions
of t of magnitude at most C/N^2. Thus each such term is controlled
by (DPM1.1), even when its coefficient switches infinitely often:

\[
 \left|\int_0^T c(t)m_\xi(t)\,dt\right|
       \le\|c\|_\infty\int_0^T|m_\xi(t)|\,dt.              \tag{DPM2.3}
\]

For i<j, lacunarity gives
|xi_j+xi_i|>=|xi_j|/2 and |xi_j-xi_i|>=|xi_j|/2. Therefore

\[
 \sum_j|2\xi_j|^{-\eta}
   +\sum_{i<j}\bigl(|\xi_j-\xi_i|^{-\eta}
                     +|\xi_j+\xi_i|^{-\eta}\bigr)
       \le C_\eta\sum_{j\ge1}j|\xi_j|^{-\eta}
       \le C_\eta\Omega^{-\eta}.                          \tag{DPM2.4}
\]

This proves (DPM2.1) for a finite bank. For a countable bank, retain
the full denominator n(t,u), truncate the numerator after j=M, and
insert the indicator n>=N. These truncated normalized scores have
magnitude at most one, and their diagonal constant term is at most
1/(2N). The same summable oscillatory bound applies uniformly in M.
Their pointwise limits are the full score because the number of
active modes is finite. Dominated convergence proves the assertion.
Tonelli against H gives (DPM2.2).

This proof also allows multiplication of the occupation integrand by
any deterministic measurable time weight in [0,1], including the
discount in SAC. It does not allow an arbitrary correlated path
weight to be pulled outside the expectation.

## DPM3. Original velocity energy and the solution-color interface

Now suppose alive source velocities obey |V_t|<=R_s, and H is a
bounded probability density supported in |u|<=R_h. Define the
original carré du champ

\[
 \Gamma_K F(t,x,v)=\int
          |F(t,x,v+j)-F(t,x,v)|^2K(t,x,v,j)\,dj.
\]

The full stable lower bound gives, for every bounded field F,

\[
 \int H(u)|F(t,x,u)-F(t,x,v)|^2\,du
                         \le C\Gamma_KF(t,x,v),
                         \qquad |v|\le R_s,                \tag{DPM3.1}
\]

where C depends on lambda, d, sigma, R_s, R_h and ||H||_infinity.
Indeed |u-v|<=R_s+R_h on the receiving support, so K dominates
a fixed positive constant times Lebesgue measure there. An infinite
right side makes the inequality automatic.

With

\[
 M_g=\mathbb E\int_0^\zeta g(t,X_t,V_t)^2\,dt,
 \qquad E_g=\mathbb E\int_0^\zeta\Gamma_Kg(t,X_t,V_t)\,dt,
\]

the square triangle inequality gives

\[
                         M_g\le2C E_g+2B_g.                \tag{DPM3.2}
\]

Hence a decoder of (DPM1.4) cannot remain high on a fixed positive
amount of actual occupation while its original jump energy tends to
zero as N grows. The arbitrary phase changes have not been charged
as a source derivative; no such derivative was taken.

For an actual color 0<=F<=1, define M_F and E_F analogously and set

\[
 A_H=\mathbb E\int_0^\zeta\!\int H(u)
              |F(t,X_t,u)-g(t,X_t,u)|^2\,du\,dt.
\]

Exactly as in FBE, applying (DPM3.1) to F and then comparing its
RECEIVING values with g yields

\[
                       M_F\le2C E_F+4A_H+4B_g.             \tag{DPM3.3}
\]

All measures in this estimate are the original stopped source
occupation followed by the same virtual receiving velocity. No new
process is launched and no density of (t,X_t) is assumed.

If only the current-state error

\[
 A_{\rm src}=\mathbb E\int_0^\zeta
       |F(t,X_t,V_t)-g(t,X_t,V_t)|^2\,dt
\]

is small, it does not replace A_H. It gives instead

\[
 E_g\ge c M_F-C A_{\rm src}-C B_g,
\]
\[
 \mathbb E\int_0^\zeta\Gamma_K(g-F)
           \ge c M_F-C A_{\rm src}-E_F-C B_g.              \tag{DPM3.4}
\]

The second line uses Gamma_K g<=2 Gamma_K F+2 Gamma_K(g-F),
with constants adjusted. Thus an accurate source-state decoder for
a low-energy high color must have an energetically significant
discrepancy on receiving states if it belongs to this architecture.

## DPM4. What has changed relative to MCO/FBE

The theorem includes the following choices without a new cost:

- arbitrary measurable focal ages T_j(t), through
  theta_j(t,v)=-xi_j dot[(T_j(t)-t)v]+theta_j^0;
- arbitrary nonlinear receiving-velocity phases theta_j(t,v);
- arbitrary measurable changes of phase offsets, and arbitrary
  selection of at least N modes from one fixed countable lacunary bank;
- arbitrary frequency directions in any dimension, subject only to
  the norm separation in (DPM1.2).

In the first bullet scalar focal ages multiply the vector v.
These are deterministic functions of the physical variables, so
fixing u leaves a bounded deterministic time coefficient. The earlier
MCO3 exponential necessary switch count was based on a weaker
integrated Fourier input. For refreshes that stay inside the fixed
bank treated here, SR0.1 eliminates that switch-count loss entirely.
No correction to MCO's valid earlier bound is needed.

This remains a restriction on a particular decoder family. General
x-dependent phases, a time-varying frequency bank without the fixed
summable difference-frequency structure, arbitrary path-dependent
phase choices, and unrestricted correlated codes are not covered.
In particular no theorem identifies a genuine solution color with
such a decoder under the receiving error A_H. That identification
cannot be replaced by current-state classification accuracy.

The Fourier exponent in SR0 is small. Neither (DPM1.1) nor this
majority-code consequence asserts Lebesgue uniform integrability of
arbitrary projected occupations or positive CSO overlap.

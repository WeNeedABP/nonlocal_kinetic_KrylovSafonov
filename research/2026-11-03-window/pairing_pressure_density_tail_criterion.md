# A pressure-density-tail criterion for original-profile chart fidelity

Date: 3 November 2026. Author: `/root/intrinsic_pairing`.
Status: conditional auxiliary theorem; independent audit requested.
The density-tail premise below is NOT established for the unrestricted
sharp family. The constant-row positive-age example pays it in a proper
class only. No density hypothesis is added to the target.

## PDT1. Same-law setting and the physical square receiver budget

Work in the exact fixed genuine K,R scope of KRC/BCI/MC, with one position
and one velocity, immutable `I in {0,1}`, and one fixed original continuous
profile `U`. All phase/current/source fields share the lawful observation.
The alive velocities obey `|v|<=R`; receiving thresholds satisfy `|r|<=L`.
On the retained physical compact assume `|U(t,x,r)|<=B` and the paid
original budgets

\[
 \int\!\!\int |U(t,x,v)-I|^2\,d\nu_t(x,v,I)\,dt
 +\int\!\!\int\!\!\int
 |U(t,x,v+w)-U(t,x,v)|^2K(t,x,v,v+w)dw\,d\nu_tdt
 \leq\Delta.
 \tag{PDT1}
\]

For a selected GSL/GSC law this is the ORIGINAL-row part of its paid
new-law energy with the actual forcing restoration, not a claim that
the original profile stays a new-law martingale. Finite mass and compact
time length are uniformly bounded. A modest enlargement of the compact
is understood for the observation.

Since `|v-r|<=R+L`, the stable lower floor gives

\[
 \int_{-L}^{L}\!\int\!\int
       |U(t,x,r)-I|^2\,d\nu_t(x,v,I)\,dt\,dr
 \leq C_{R,L,\lambda,\sigma}\Delta.
 \tag{PDT2}
\]

Indeed use `|U(r)-I|^2<=2|U(r)-U(v)|^2+2|U(v)-I|^2` and
`K(v,r)>=lambda(R+L)^(-1-sigma)`. The singular point `r=v` is
irrelevant to the receiving integral. This is an actual occupation
measure calculation and needs no base density.

Write the observed horizontal discrepancy

\[
 E_e(t,x,r)=h_{1,<r,e}-U(t,x,r)h_{<r,e}.
\]

For EACH fixed original profile, observation is removed first. Uniform
continuity on the retained compact transfers (PDT2) to the common
observation with an error tending to zero. Cauchy--Schwarz and bounded
alive velocities therefore give

\[
 \limsup_{e\to0}\int |E_e|\,dt\,dx\,dr\leq C\sqrt\Delta.
 \tag{PDT3}
\]

If the profile/family has no uniform temporal modulus, this statement
still uses KRC's lawful profile-by-profile time-after-space diagonal.
No family-uniform modulus is presumed.

## PDT2. Exact pressure tail that is sufficient

Let

\[
 N_e=\begin{pmatrix}P_{\psi,e}&-m_{\psi,e}\\-j_e&\rho_e\end{pmatrix},
 \quad\psi(v)=\arctan v,\quad
 \mathcal P_e=\rho_eP_{\psi,e}-j_em_{\psi,e}\geq0.
\]

KRC's same posterior binary clearance, and MC's whole-current pair
calculation, imply pointwise in observed base

\[
 \int_{-L}^{L}|N_eE_e(t,x,r)|dr
 \leq C_{K,R,L,B}\mathcal P_e(t,x).
 \tag{PDT4}
\]

This follows by the triangle inequality from the TWO already proved
estimates for `N_e h_1` and `N_e h`: a bounded `r`-dependent multiplier
`U` does not need to be differentiated for this mass estimate.

For any threshold `A>=1`, split physical base points by `rho_e<=A`.
On that set `|N_e|<=C_R rho_e<=C_RA`; use (PDT3). On its complement use
(PDT4). Thus the precise bound is

\[
 \limsup_{e\to0}\int|N_eE_e|
 \leq C A\sqrt\Delta+
 C_{K,R,L,B}\limsup_{e\to0}
       \int_{\{\rho_e>A\}}\mathcal P_e\,dt\,dx.
 \tag{PDT5}
\]

All integrals are on the fixed retained physical compact and threshold
strip. The chart integral of `|N_e E_e|/det DS_e` is EXACTLY the left
physical integral; there is no missing Jacobian.

Consequently a family with `Delta_n->0` has vanishing pressure-amplified
horizontal discrepancy if

\[
 \lim_{A\to\infty}\sup_n\limsup_{e\to0}
  \int_{\{\rho_{n,e}>A\}}\mathcal P_{n,e}\,dt\,dx=0.
 \tag{PDT6}
\]

This is a precise additional NO-CONCENTRATION premise. It is weaker than
an arbitrary fixed `L^p` bound on all phase/spatial densities. It refers
to the SAME population and pressure as the chart. No arbitrary
dominated history current or different observation law is substituted.

## PDT3. Checkable sufficient hypotheses and rates

Each of the following pays (PDT6), with the stated extra premise:

1. If `rho_{n,e}<=M` uniformly on the enlarged compact, then
   `int |N_eE_e| <= C M sqrt(Delta_n)+o_e(1)`.
2. If the actual spatial densities are uniformly bounded in
   `L^{2+epsilon}(dt dx)`, positive convolution preserves this bound.
   Since bounded velocity gives `mathcal P_e<=C_R rho_e^2`, the tail in
   (PDT5) is at most `C A^(-epsilon)`. Choosing
   `A=Delta^(-1/[2(1+epsilon)])` gives the rate
   `C Delta^(epsilon/[2(1+epsilon)])`.
3. If `mathcal P_e` is uniformly integrable relative to physical
   `dt dx`, then the bounded total occupation mass implies
   `|{rho_e>A}|<=C/A`; uniform integrability pays its pressure tail.
   This gives a qualitative result without a claimed rate.

The fixed bounded-velocity restrictions remain in these statements.
The K,R dependence in (PDT4)--(PDT6) must still be tracked before any
unrestricted stop-removal argument.

The exponential bound for the ACTUAL PATH pressure clock in BCI15--17
does not imply (PDT6). PCT/SCP has a bounded order-one crossing clock and
an order-one pressure mass concentrating in a shrinking physical base
region. A pathwise clock-tail estimate and uniform integrability of its
projected density are different statements.

## PDT4. Source-clock terms are separate and can be stated exactly

The remaining part of the MC forward matrix is

\[
 DS_e-N_e=\begin{pmatrix}a_e&0\\G_{1,e}&1\end{pmatrix},
 \quad a_e\leq1+C\beta_e,\quad |G_{1,e}|\leq\beta_e.
 \tag{PDT7}
\]

If the clock measure decomposes as

\[
 \beta=b(t)dt+\beta^{\rm rare},\qquad
 \|b\|_\infty\leq B_t,\qquad
 \beta^{\rm rare}(I)\leq\varepsilon_{\rm rare},
 \tag{PDT8}
\]

then its contribution satisfies

\[
 \limsup_{e\to0}\int|(DS_e-N_e)E_e|
 \leq C(1+B_t)\sqrt\Delta+C\varepsilon_{\rm rare}.
 \tag{PDT9}
\]

For the rare part use the pointwise bound `|E_e|<=C_{R,B} rho_e`,
integrate in space and threshold, and use uniformly bounded total
phase mass at each observed time. This is valid for a rare TIME
MEASURE, including atoms; it does not pretend that it has a bounded
density. The regular part uses (PDT3).

For the original individually killed law, bounded-test generator
sources contribute `C dt` and genuine death variation is a possible
rare part. For GSC, the actual extra phase source has time variation
`<=2(f_h+lambda_A S_h)dt`, so one may take `B_t<=C(1+h^-1)` before
adding rare deaths. Thus an explicitly chosen diagonal
`sqrt(Delta)/h->0` pays that regular clock cost; it does NOT pay the
pressure tail (PDT6). True sharp initial/terminal faces and normalized
time-cutoff errors remain separate, exactly as in PWF5 and PCT4.

Combining (PDT5) and (PDT9) is a complete CONDITIONAL whole horizontal
chart-fidelity bound. Vertical components are the separately paid
physical receiving estimates because the base map fixes `r`.

## AGE1. A fixed positive age pays density in the additive constant-row class

Here is a direct proper-class payment, to show what information is missing
in PCT/SCP. Suppose the original row is independent of `(x,v)` and constant
in time, with full stable comparability. Its even Levy exponent satisfies

\[
 \Psi(\xi)=\int(1-\cos(w\xi))K(w)dw\geq c_\lambda|\xi|^\sigma.
\]

For the additive kinetic process started from one phase point, the joint
Fourier transform of its random position/velocity increment is

\[
 \exp\left[-\int_0^t\Psi(\eta+(t-r)\xi)dr\right].\tag{AGE1}
\]

The elementary finite-dimensional norm equivalence

\[
 \int_0^1|a+ub|^\sigma du\geq c_\sigma(|a|^\sigma+|b|^\sigma)
\]

holds because the continuous positive left side has a positive minimum
on the compact set `|a|^sigma+|b|^sigma=1`. Its only possible zero would
make `a+ub` zero for every `u`, forcing `a=b=0`. Applied with
`a=eta`, `b=t xi`, it makes (AGE1) integrable in both Fourier variables.
Fourier inversion therefore supplies a bounded phase density with

\[
 \|p_t\|_\infty\leq C t^{-1-2/\sigma}.\tag{AGE2}
\]

Mixing arbitrary initial probability laws preserves that bound, because
their deterministic transported initial phases merely translate the
kernel. The same argument works for `K-j_A`: its residual lower floor
only changes the constant.

Suppose the chosen GSL slab starts a fixed time `t_* >0` after the
original launch. In this additive class the survival-biased left law is
the actual residual-channel law aged for at least `t_*`; hence it has
phase density at most `C t_*^(-1-2/sigma)`. Conditional on the subsequent
distinguished time, free kinetic shear, additive residual increments,
the forced velocity convolution, and the original additive postfuture
all preserve a phase `L^infinity` upper bound. Integrating over its TRUE
distinguished-time density does not introduce `1/h` into that upper bound.
Thus the actual selected law satisfies the same phase-density bound,
uniformly in the selected short-slab length `h`.

The genuinely killed alive sublaw is dominated by this selected law.
With its velocity bound `R`, its spatial density is consequently at most

\[
 \rho_{\rm alive}(t,x)\leq2R C t_*^{-1-2/\sigma}.\tag{AGE3}
\]

This pays PDT3(1) for the actual own chart, with an explicit positive-age
cost. An initially bounded JOINT phase density gives the same conclusion
without waiting for `t_*`, since shear and additive convolution preserve
that bound. A bound for the spatial marginal alone would not suffice:
position/velocity correlation can focus under a later shear.

## AGE2. The exact non-transfer to the unrestricted row

Formula (AGE1) uses independent additive increments. For a merely
measurable row depending on `(t,x,v)` or actual history, conditioning on
its residual path generally conditions on the same lower-floor noise;
the factorization (AGE1) is not available. Splitting off a stable lower
channel does not restore that independence. No phase density is obtained
for the unrestricted target by this calculation.

Likewise a GSL source is a velocity convolution at a true random time;
it does not itself create a spatial density at that time. The actual
initial/left-edge spatial law and its positive age must be controlled.
The conditional pressure criterion has therefore isolated the remaining
interface rather than eliminated it.

## Provenance and next executable test

PDT2 is the bounded-velocity form of PWF's physical receiver estimate,
rederived here from the exact lower row. KRC/MC supplies (PDT4); the new
combination is the explicit HIGH-DENSITY PRESSURE TAIL in (PDT5), its
separation from the source-measure clock, and its proper-class positive-age
payment for the actual selected law. Existing additive-row Holder results
are not claimed as new.

Next test (PDT6) on the SAME macroscopic original sharp family using an
actual crossing/source estimate. Any attempted derivation from BCI's
exponential clocks must explain why PCT/SCP's physical-base concentration
cannot occur at fixed positive age; the clock bound alone is insufficient.

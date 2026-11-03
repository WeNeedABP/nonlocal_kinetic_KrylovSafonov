# Finite-chain check of the selected entropy reference and its signed payments

Date: 2026-11-03. Author: `/root/defect`.
Status: material finite-model computation with exact discrete identities.
This is not a continuum test, a sharp-failure family, or a target theorem.

Code: `defect_entropy_reference_probe.py`.
Full output: `defect_entropy_reference_probe_n32.json`.
The script imports the inherited finite kinetic chain from
`../2026-11-03-window/communication_same_field_control_probe.py` and
records both source SHA-256 values in its output.

## 1. Actual experiment and limitations

The two initial anchors lie in the same periodic 32 by 33 phase grid,
have zero velocity, and are separated spatially by 0.25. The horizon is
one, sigma is one, and the common original control lies in [1,16] on
each state/time/dyadic mark band. Twenty-five deterministic ascent steps
maximize the original terminal total variation, reaching

    TV = 0.5936693059039515,
    average terminal classification error = 0.20316534704802425.

The terminal payoff is the common optimal binary classifier of the two
computed endpoint masses. The original common control is then frozen.
The new backward construction chooses a deterministic additive
reference row from the sign of the ORIGINAL-law entropy response,
exactly as in LER/HSE at the discrete time levels. It also constructs
separate label-specific references for comparison.

The model has positive upwind spatial jumps, periodic velocity, and no
unresolved small or exterior stable marks. The binary terminal test
does not have a uniform continuum sharp-alpha modulus. The original
error is about 0.20, not a small parameter tending to zero. These facts
exclude any inference about normalized sharp failure.

## 2. The discrete entropy ledger includes two extra terms

Write the transition as `P_k=I+dt G_k`, and let the selected backward
test satisfy `u_n=P_(a_n)u_(n+1)`. The reference response and all paired
mark curvatures use `u_(n+1)` under the actual original population at n.
For each retained label potential phi,

\[
\begin{split}
 E\phi(u_{n+1}(Z_{n+1}))-E\phi(u_n(Z_n))
 ={}&dt E\phi'(u_{n+1})(G_k-G_a)u_{n+1}\\
    &+dt E H_k(u_{n+1})-E B_n^{\rm time},
\end{split}
\]

where

\[
 B_n^{\rm time}
 =\phi(u_n)-\phi(u_{n+1})
       -\phi'(u_{n+1})(u_n-u_{n+1})\ge0.
\]

The artificial upwind transport contributes positive jump heat even
though its drift cancels between the two generators. Therefore the
full exact identity is

\[
 I_\delta-T_\delta
 =R_{\rm velocity}-H_{\rm upwind}+B_{\rm time},
\]

with

\[
 R_{\rm velocity}
   =J-\lambda C-DQ-C_{\rm row}
\]

from HSE. The time Bregman term has a POSITIVE sign here and cannot be
discarded as though the explicit Euler scheme were continuous time.
It becomes appreciable when delta is small at this fixed time mesh.

The implementation checks the mark identity, band identity, backward
selector response, full discrete entropy identity, and exact signed
decomposition. Across the three runs their largest absolute errors are
below `1.2e-14`; the full entropy identity errors are below `3e-16`.
Reference values remain in [0,1].

## 3. What the new nonnegative payments actually do in this model

All entries below are integrated over actual original occupation. The
lower ellipticity constant is one, D is fifteen.

| delta | smaller Jordan J | lower heat lambda C | extra heat DQ | row alignment | signed velocity excess |
|---:|---:|---:|---:|---:|---:|
| 0.10 | 1.239199 | 0.141354 | 0.568807 | 0.557763 | -0.028725 |
| 0.03 | 0.923528 | 0.109160 | 0.548551 | 0.483561 | -0.217743 |
| 0.01 | 0.748537 | 0.112152 | 0.800391 | 0.458218 | -0.622225 |

The two payments retained by HSE have the same order as the apparent
Jordan obstruction. In the delta=0.10 experiment, the sharp box envelope
`J-lambda C-DQ` is 0.529038, but the actual row-alignment payment removes
0.557763. For delta=0.01 that box envelope is already negative. Thus
dropping either heat structure or original-row alignment would give a
materially different diagnosis of this particular model.

The corresponding discrete corrections and true entropy differences are:

| delta | upwind heat | time Bregman | initial minus terminal entropy | reference endpoint overlap |
|---:|---:|---:|---:|---:|
| 0.10 | 0.041850 | 0.025046 | -0.045529 | 0.783209 |
| 0.03 | 0.082849 | 0.109667 | -0.190925 | 0.838277 |
| 0.01 | 0.147543 | 0.384833 | -0.384934 | 0.850461 |

The negative entropy differences are compatible with the non-small
original terminal classification error. They do not show that the
positive initial-overlap deficit in a normalized failure has been paid.

Separating the two label-specific reference selections changes the
numbers only slightly in this symmetric example; it does not give a
numerically monotone improvement at every delta. For example the
separate average Jordan is 1.232842 at delta=0.10 but 0.929026 at
delta=0.03, compared with common-reference values 1.239199 and 0.923528.
This confirms the reason for HSE6's explicit non-monotonicity caution:
changing a backward selector changes its test.

## 4. Reproduction and mathematical consequence

The deterministic run was

    python research/2026-11-03-evening/defect_entropy_reference_probe.py \
      --output research/2026-11-03-evening/defect_entropy_reference_probe_n32.json

Measured execution time was 11.80 seconds. The full output retains each
remaining-age band's payments, all reference checks, exact parameters,
and the optimization curve. No numerical process remains running.

The useful consequence is methodological and concrete: in an actual
same-field finite kinetic model, the extra negative-curvature heat and
the exact original-row alignment can remove most or all of a large
smaller-Jordan upper bound. A future closing estimate should retain
these terms. No new uniform bound on them, or on their remaining excess
in the normalized continuum package, follows from this computation.

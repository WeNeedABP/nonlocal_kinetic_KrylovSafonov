# A finite-cell ordinary receiving trace for the next investigation

Date: 2026-11-09 UTC. Recorded by `/root` from the final calculation
of `/root/scalar_endpoint`, with the measure-version correction retained.

Status: **FOLLOW-UP IDENTITY; not separately independently audited.**
The finite-cell derivation below is explicit. Its instantaneous limit
is an OPEN obligation. This note is not an additional checked source
record and does not resolve the target.

Use the unchanged common physical family Q and its selected residual
family R/source interlacing from USC and UBG. Fix a strict finite
interval [s,t], put F_st=int_s^t f, and start with the ordinary
tagged incoming pair mu_s. On the branch with exactly one genuine
source event, at u, the tagged endpoint pair is

    nu_u^i=mu_s^i R_(s,u) G_u R_(u,t),
    nu_u=nu_u^0+nu_u^1,
    beta_u=dnu_u^1/dnu_u.

The ordinary endpoint posterior is b_t=dmu_t^1/dmu_t. The ordinary
phase law mu_t is the mixture over ALL independent source-clock
histories. For a general mixture of tagged pairs xi_c with posterior
b_c, conditional least squares gives the exact Jensen deficit

    r(E_c xi_c)-E_c r(xi_c)
      =E_c int xi_c(dz)[b_c(z)-b_(E xi)(z)]^2.

Every conditional channel sequence has risk at least r(mu_s).
On the one-source branch its risk increment is at least the true
birth gap D_(G_u)(mu_s R_(s,u)). Keeping that increment and the
one-source part of the nonnegative Jensen deficit yields

    r(mu_t)-r(mu_s)
      >= exp(-F_st) int_s^t f(u)
          [D_(G_u)(mu_s R_(s,u))
            +int nu_u(dz)[beta_u(z)-b_t(z)]^2]du.

Thus the genuinely positive-age receiving-to-ordinary endpoint
refit is paid across each finite cell. Summing over any deterministic
partition bounds the sum of these nonnegative cell refits by the
physical risk increase, hence by the native O(alpha+alpha^2) budget.

The version issue is resolved ONLY in the integrated sense:

    exp(-F_st) int_s^t f(u)nu_u du <= mu_t.

Consequently replacing b_t by any other mu_t-a.e. version does not
change the integrated displayed refit. Do NOT infer that each
individual nu_u is absolutely continuous with respect to mu_t:
continuous mixtures can have singular component measures. A jointly
measurable family of beta_u is taken under its own kernel marginals.

The remaining executable test is to identify the limit of these
positive-age refits as the cell mesh tends to zero. One must show
that their integrated joint receiving measures and scores converge
to the desired actual-time receiving trace, with the lower bound
needed for the native current. Weak phase continuity alone does not
identify a merely measurable posterior on another receiving measure.
The finite-cell inequality is not that missing limit theorem.

## Sharper last-source form, recorded before the window deadline

The final calculation improves the incoming law in the preceding
identity from mu_s R_(s,u) to the ORDINARY mu_u. Exact interlacing
has the last-source decomposition, for each tag,

    mu_t^i=exp(-F_st) mu_s^i R_(s,t)
       +int_s^t f(u)exp(-F_ut) mu_u^i G_u R_(u,t)du,
    F_ut=int_u^t f.

The history before the last source is unrestricted, hence uses the
ordinary mu_u. The no-source tail after that event is R_(u,t).
All mixture weights are deterministic and sum to one. Let

    nu_u^i=mu_u^i G_u R_(u,t),
    beta_u=dnu_u^1/dnu_u.

Its common-channel risk increase from mu_u is the squared difference
between b_u at the incoming phase and beta_u at the endpoint. The
mixture-concavity remainder is the endpoint square between beta_u
and b_t. Conditional orthogonality combines these two squares. Since
r(mu_u)>=r(mu_s), retaining the last-source branches gives

    int_s^t f(u)exp(-F_ut)
       int mu_u(dz)G_u(z,dz')R_(u,t)(z',dz'')
                          [b_u(z)-b_t(z'')]^2 du
       <=r(mu_t)-r(mu_s).

This uses the ordinary incoming posterior and the ordinary endpoint
posterior, at different physical times with a genuine intervening
residual continuation. Summed deterministic cells telescope to the
native budget without an O(F_st^2) comparison error.

On a strict finite prefix, refine a deterministic time partition and
an integrated-source-clock partition together. Both the largest
time-cell length and the largest clock mass tend to zero. Removing
the displayed exponential in each cell then costs at most
exp(max_cell F), which tends to one. Thus the unweighted positive-age
squares have a uniform native bound while their ages tend to zero.
This strengthens the available compactness input, but does not
identify the limiting posterior on the new receiving measure.

The endpoint VERSION statement is still integrated only:

    int_s^t f(u)exp(-F_ut)nu_u du <= mu_t.

No componentwise absolute continuity is inferred. The instantaneous
trace limit as cell lengths and source-tail ages tend to zero remains
unproved. In particular, the displayed positive-age square cannot
simply be replaced by [b_u(z)-b_u(z')]^2. This sharper form is saved
as the next receiving-trace test, with the same unreviewed status as
the rest of this follow-up note.

Inputs: UBG `e9554427202a5e77a289860b99f52c0c53e6714d`, USC
`b8de7278c1b68c9e941566a057b08c3393d7d9bd`, and HPI
`4b634b0f797637932076ec6346b7230dd28641f6`.

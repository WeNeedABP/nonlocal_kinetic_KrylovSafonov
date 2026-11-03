# Independent audit of the common entropy-good copy band

Date: 2026-11-03. Auditor: `/root/defect`.
Source: `comm_entropy_good_copy_band_with_covariance.md`, frozen Git
blob `61b31433e7800140ac7f33a816fd1958e05a37e8` (EBC).
Verdict: **NO_GAP_FOUND in the stated conditional interface scope**.
This is an independent reconstruction, not formal verification or
a proof of the remaining physical-current coercivity.

## Exact inherited interfaces checked

The complete HMI (`6287d13e4f54930c171fdb519805f111a9e217bc`),
BAT (`05940f0e05aa4980508ae862a37c20d92e6c699e`),
RDP (`478d69dfa815241ead7a3dcee872d1626bc8653d`) and
SMP (`744453e33900aa51ff0a9c1fe37d89575aa495df`) statements and
proof sections were read. They support the following compatible use.

* The population is the same original alive law, with one genuine stop
  and weight `(1+|V|^2)^(-1)` at every copy width. The optional BCM
  population uses one fixed positive mixture, one physical source clock
  and one eta during the band comparison. Its moving age component is
  bounded only by its positive expected mass, as SMP requires.
* BAT permits an independent spatial stable copy with width ell by
  taking its auxiliary h=ell. Its actual source cap retains PRE alive
  flags and the original POSTsource values, including immediate deaths.
  The same classifier has no larger squared error after multiplying
  the ordinary population by `w<=1`. The mixture adds at most `eta T`.
* RDP/SMP use the same incoming spatial observation `X+G_ell`, physical
  buffer, stop and weight. Their exceptional-mass bound is for the
  actual within-color posterior. The factor `ell/Psi_sigma(ell)` is
  uniformly bounded on the small-width range in all three order cases,
  so EBC's coarser delta_i is valid.
* HMI differentiates or halves only the independent copy of a fixed
  physical population. Its identities therefore do not change the
  physical source clocks, impose future survival, or acquire a hidden
  derivative of the age population with respect to copy width.

The small-width hypotheses `ell<=ell0` and
`epsilon ell^(sigma/(1+sigma))<=t_*` can be ensured by taking the
entire block deep enough. The independent sharp-family floor is
`s_(2N)<=c_*/alpha`. These restrictions are compatible when N is a
sufficiently small fixed multiple of `1/alpha` and alpha is small.

## Mass and stopping choices are compatible

There is a potential false shortcut here which EBC correctly avoids:
using only `w>=1/[1+(2R)^2]` on the entire alive region would make the
displayed lower mass shrink when the velocity stop R is enlarged.
Instead fix a bounded velocity core first. The inherited uniform
original beta moment gives a core radius R_core such that, throughout
the fixed physical strip, each immutable color puts a fixed positive
mass in that core. More explicitly, for color probability pi_i>0 one
can arrange

    P(I=i, |V_t|<=R_core)>=pi_i/2.

Make the true death mass at most pi_i/4. Then its alive weighted mass
at each time is at least

    pi_i/[4(1+R_core^2)],

independently of further enlargement of the actual velocity stop.
Integration over `[t_*,T]` supplies a fixed positive M_i; the ordinary
component of a BCM mixture loses at most another factor two.
RDP's constants are uniform in the genuine stop, so its death error
can then be made smaller than the fixed mass bound. BAT/HMI constants
may depend on the resulting fixed alive velocity bound; that bound
is fixed before the alpha/band selection limit. This establishes the
compatibility asserted in EBC1.

## Exact decrement and the common selection

The chosen width ratio `theta=2^(-1/sigma)` gives
`ell_(j+1)^sigma=ell_j^sigma/2`, precisely the half-intensity stable
split. Under the resulting Markov chain from the same original state
to the finer observation and then to the coarser observation,

    b_j(Y_j)=E[b_(j+1)(Y_(j+1)) | Y_j].

Conditional variance gives exactly
`D_j=R_j-R_(j+1)`, including the subprobability mass normalization.
Zero-mass physical times contribute zero. Summing over the same N
bands telescopes to at most R_N, and hence to the actual BAT bound
r_N. This proves the common index with `D_j<=r_N/N`. It selects the
one binary posterior decrement, not a separate index for each color.

At that index, Markov's inequality applied to the positive measure
`p_j dt dy` gives the high-local-decrement mass bound
`r_N/(N tau_N)`. Since `p_ij<=p_j`, the same bound holds for each
color before intersection with its own covariance-good set. The
weighted-mass union bound then gives EBC10. Choosing
`tau_N=sqrt(r_N/N)` pays both local decrement and exceptional mass;
the zero-risk case is correctly treated separately.

The relative stable-kernel score used in HMI is globally bounded by
`C/ell_j`. Applying conditional Cauchy--Schwarz before integration
gives the pointwise form
`ell_j^2 |grad b_j|^2<=C q_j/p_j`. Thus EBC11 genuinely holds on
the same selected sets, rather than following from an incorrectly
localized version of only an integrated estimate.

## Physical work, rates and retained limitations

For the same weighted law, its physical velocity flux is the original
weighted velocity flux, with all weight/source changes kept in the
separate physical source ledger. Since alive velocity is bounded,
`|Cov(I,V|Y)|^2<=R_*^2 b_j(1-b_j)`. Cauchy--Schwarz in output and
physical time therefore gives exactly

    ell_j integral 2|grad b_j dot (j_1j-b_j j_j)|
                  <=C R_* sqrt(R_j D_j)
                  <=C R_* r_N/sqrt(N).

The last inequality uses the correct monotonicity `R_j<=R_N` for
finer copies. Substituting `N` comparable to `1/alpha` and the BAT
rate gives the three powers and logarithmic factors in EBC13.
The fixed choice of eta may depend on alpha before j is chosen; the
condition `eta T<=C F(s_N)` has not been assumed for a fixed positive
eta as alpha tends to zero.

The source expressly retains the essential limitations. The two
color-good output sets need not overlap. Within-color covariance does
not lower-bound `Cov(I,V|Y)`. Neither the good local score nor the
covariance floor controls `1/p_j`. The factor ell_j remains in the
physical-current estimate, whereas changing from linear copy width
to the kinetic copy parameter introduces its stated inverse-width
power. The heat decrement is invariant as a parameter integral; the
ordinary physical-current integral is not. Finally the macroscopic
EWR lower quantity has not been assigned to every shrinking selected
band. No gap was found once these scopes are retained.

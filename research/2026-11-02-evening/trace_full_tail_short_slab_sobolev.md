# Uniform short-slab Sobolev chains with the full stable tail

Date: 2026-11-03. Author: `/root/trace_geometry`.
Status: auxiliary extension; independent audit requested.
For 1<sigma<2 the full-tail chart has uniform W^(1,p) compactness,
1<p<sigma. No uniform H1 or Lipschitz bound is asserted.

## FWS1. Exact full-tail actual-law assumptions

Use FRC's scalar position/scalar velocity theorem, with the entire
original increment-even stable upper row. Fix `1<p<sigma`. Consider
actual conservative laws nu_h on slabs `I_h=[s_h,s_h+ell h]`, with

    mass(nu_h,t)<=M_*,
    sup_(h,t) integral |v|^p nu_h,t(dx,dv)<=P_(p,*),
    sup_(h,t) integral |x| nu_h,t(dx,dv)<=X_* .          (FWS1)

They have the true martingale velocity and integrable path supremum
required by FRC, and its actual-slab spatial nonatomicity assumption.
The original-row phase equation has a finite signed source Q_h.
For compact smooth eta its cumulative entropy source satisfies

    |G_eta,h(t,x)|<=C_eta c 1_(I_h)(t),    c=1/h>=1.    (FWS2)

For the localized source/current statements additionally assume

    projection_(t,x) |Q_h|<=C c rho_h(dt,dx)           (FWS3)

on the retained relative interior. All true phase/source marks are
kept. These are actual paid assumptions, not moment conclusions
deduced from a formal weighted forward equation.

FRC6 verifies them for the full-tail positive-floor LMT law, when
its given original law has a finite initial p moment and the stated
nonatomicity. The finite annular source has bounded marks; its
actual source-by-source future estimate gives FWS1, B_h>=1 gives
FWS3, and the original compact-entropy generator plus the signed
linear source gives FWS2. The same formulation applies to GSC on
a fixed relative interior once its full-tail p-moment hypotheses
are paid. No existence of a full-tail whole-graph law for the main
target is asserted here.

Extend by the true free endpoint laws, as in FRC/HST. Define
`beta_h=c 1_(s_h-h,s_h+(ell+1)h)` and add its time hinge to the raw
convex potential. Its total mass is ell+2. The uniformly bounded
first-moment gradients keep common chart/inverse boxes bounded.
Use common positive COMPACT base observation with time support
smaller than h/4. The local second moment needed to define its
Hessian is supplied by FRC2; it is not a global second moment.

## FWS2. The p-th source-square replacement

At a positive observation scale write

    A_beta=[[1+P+beta,-j],[-j,1+rho]],
    J=1+rho+P+pi+beta(1+rho),   pi=rho P-j²>=0,
    P_p=integral |v|^p nu(dv).                        (FWS4)

Every quantity is locally finite. The compact entropy adjugate
formulas are the same as HST6. Compactness of eta and the global
pair bounds from RCC/FRC show that all terms are uniformly bounded
except `G_eta j/J` in the SECOND chart derivative. In particular

    ||partial_1 c_eta||_infinity<=C_eta.              (FWS5)

Holder under the positive observed velocity measure gives

    |j|^p<=rho^(p-1) P_p.                             (FWS6)

Since `|G_eta|<=C_eta beta` and `J>=beta rho`, smooth change of
variables yields

    integral_K |G_eta j/J|^p dy
       =integral_(G(K)) |G_eta|^p |j|^p/J^(p-1) dt dx
       <=C_eta integral beta P_p dt dx
       <=C_eta (ell+2) P_(p,*).                       (FWS7)

At beta rho=0 the numerator vanishes. Positive common convolution
preserves the global p-moment bound and the total mass of beta.
Thus on each fixed chart box K,

    ||c_eta||_(W^(1,p)(K))+||c_eta||_infinity<=C_(eta,K),
    ||partial_1 c_eta||_infinity<=C_eta,              (FWS8)

uniformly in h and observation scale. Rellich compactness gives
strong Lp_loc and weak W^(1,p)_loc subsequences. The uniform bound
on the potentials upgrades strong convergence to EVERY finite Lq
on a compact box, including q=p/(p-1). One can retain a countable
compact-entropy family simultaneously.

The calculation uses the globally finite p moment in FWS1. It does
not multiply the time-collapsed local second-moment estimate by c,
and does not pretend that the resulting beta P integral is uniform.

## FWS3. Uniform normalized-clock compactness

Choose NSC's bounded smooth monotone clamp vartheta, identity on
[0,ell], with `0<=vartheta'<=1` and derivative supported in
(-1/2,ell+1/2). Let

    Theta_h(y)=vartheta(c[tau_h(y)-s_h]).              (FWS9)

On its derivative support the observed beta is c. Therefore

    0<=partial_1 Theta_h=c vartheta'(1+rho)/J<=1,
    integral_K |partial_2 Theta_h|^p dy
        <=c integral_(support vartheta') P_p dt dx
        <=C_ell P_(p,*).                              (FWS10)

The functions are uniformly bounded. They have the same strong
Lq_loc convergence for every finite q and weak W^(1,p)_loc
compactness as the compact entropy potentials.

Keep the rescaled velocity measure

    ntilde_h(dy,dv)=c vartheta' nu_h(G_h(y),dv)/J_h dy. (FWS11)

It has base density at most one and a uniform p-th velocity moment
on the retained time region. Its velocity mark is therefore tight.
Along a subsequence write its limit as `ntilde_y(dv)dy`, with base
mass mtilde<=1. The inequality

    partial_1 Theta>=mtilde                            (FWS12)

follows exactly as in NSC. No monokinetic limiting graph is inferred.

## FWS4. Jacobians below the usual H1 exponent

At positive scales the exact identity is

    Jac(Theta_h,c_eta,h)=integral eta(v)ntilde_h(y,dv). (FWS13)

Its passage does not require p>=2. For the distributional divergence
representation use Theta_h strongly in L^(p') and grad c_eta,h
weakly in Lp, where `p'=p/(p-1)<infinity`. This gives convergence
of the divergence of

    (Theta_h partial_2 c_eta,h,
                   -Theta_h partial_1 c_eta,h).

The right side of FWS13 is uniformly L-infinity, so its measure
limit is exactly the velocity-average density. To identify the
limiting distribution with the pointwise determinant, note that
both FIRST chart derivatives are bounded in L-infinity by FWS5
and FWS10. Consequently

    (partial_1 Theta)(partial_2 c_eta)
       -(partial_2 Theta)(partial_1 c_eta)

belongs to Lp. Mollify both limiting functions in the base. Their
derivatives converge strongly in Lp; the first derivatives keep
their uniform L-infinity bounds and hence also converge strongly
in any finite Lq on compact sets. Each product therefore converges
in L1, proving equality of the distributional and pointwise
Jacobians. It follows that

    Jac(Theta,c_eta)=integral eta(v)ntilde_y(dv)        (FWS14)

almost everywhere. This argument uses the specific one-direction
derivative bound; it is not a claim about Jacobians of arbitrary
W^(1,p) maps below exponent two.

## FWS5. Full-current base bounds and the whole work

FRC's full-tail estimate on a compact threshold interval gives

    integral_(−L)^L W_a da<=C_(L,sigma) rho.           (FWS15)

Its push is bounded by C rho/J. The threshold-integrated horizontal
bound is unchanged by the full tail; the additional beta term is
bounded by beta rho/J. Thus the ENTIRE current has uniformly
bounded base variation on compact threshold strips.

Use HST's explicit localization
`phi(y) chi(c[tau_h-s_h]) theta(a)`, with chi compactly supported
in a retained relative interior. All four divergence terms are
kept. The physical source is paid by FWS3 and c rho/J<=1 there;
the true time-cutoff term uses
`grad tau dot H=rho_<a/J`; the fixed chart/threshold terms use the
whole-current bound. Hence both the localized current and its
complete boundary have base variations bounded by C dy, uniformly.

Strong potential convergence now passes BOTH products
`c_eta,h T_h` and `c_eta,h div T_h`. This requires only strong L1
against their bounded base densities, supplied by FWS8. The work
has uniformly bounded Lp base variation, since the horizontal
current has bounded base variation and the potential gradient is
Lp. Mollifying the LIMIT potential in the base proves the Sobolev
product rule against the limit current and boundary. Therefore

    grad c_eta,h dot (T_h)_horizontal
        -> grad c_eta dot T_horizontal                 (FWS16)

as distributions and weak finite measures along the retained
subsequence, for the WHOLE work. The same proof applies to Theta.
It does not pass an unpaired product of two weakly converging
fields, nor separately identify every pressure summand.

Consequently NSC's normalized-current identity and actual linear
birth domination also remain valid in this full-tail scope:

    grad Theta dot T_horizontal
       =phi chi(Theta) theta(a)ntilde_y((-infinity,a))dy da,
    projection_y P_birth<=C mtilde dy,
    P_birth({grad Theta=0})=0.                         (FWS17)

Actual source marks and incoming-velocity domination are retained
exactly as in NSC. No density in all physical source variables is
asserted.

## FWS6. Scope and remaining obligations

FWS extends the uniform short-slab compact-entropy, normalized-clock,
and localized whole-work statements to the ORIGINAL full stable
tail for 1<sigma<2, using any paid moment exponent 1<p<sigma.
It is a W^(1,p) result, not an H1 or uniform Lipschitz result.

Sharp time faces outside the smooth interior localization still
need their own traces. A limiting velocity distribution may be
nonmonokinetic, as ASL already shows in the bounded-jump subcase.
No pointwise one-velocity entropy anchor, born-only normal
restriction, or physical-future/current-arc identification is
created by this extension. The sigma<=1 first-moment framework and
the unrestricted target remain open.

## Dependencies

- FRC `root_full_tail_conservative_entropy_lift.md`,
  `f4c49150c1bf1fc194388b05cb0734cc6911ab0a`, independently audited
  in `trace_audit_full_tail_conservative_entropy_lift.md`,
  `2a8a88cb37f314fe66b921a92bfdc4a51d9636a8`.
- HST `trace_short_slab_stretched_entropy_h1.md`,
  `6ac0e7170465ee5a95de30169f5479c95cf99362`.
- NSC `trace_normalized_short_slab_clock.md`,
  `25ae8a9fc3b2884d49b05c4ab4c319828cd646da`, independently audited
  in `entropy_audit_normalized_short_slab_clock.md`,
  `62781624f714af1f77d0336f57a94af029f69f79`.
- LMT/GSC supply actual source laws rather than formal phase
  reweightings. The full-tail conditional p-moment payment is the
  one stated in FRC6; no global second moment is substituted.

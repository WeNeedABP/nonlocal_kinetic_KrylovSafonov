# Actual bounded-velocity births improve the fixed-R current debt

Date: 2026-11-01. Author: `/root/stable_diagnostic`.
Status: same-pair flux estimate plus an actual source-moment calculation;
independent audit requested. The rational observation scale R is fixed.
This improves RFE's positive-lag estimate using the source chronology,
but leaves its physical zero-lag transfer unresolved.

## SMC1. A moment-refined rational flux inequality

Use RFE's common rational observation and observed pair m,n, with masses
M,N>0, ratio cap `n<=K m`, regularized entropy F, and relative rational
noise flux j. Any extra independent common Gaussian is applied BEFORE
the independent rational noise; convolution commutes, so this loses no
generality. Put

    a=2/(d+3), p=1-a=(d+1)/(d+3),
    E=integral (R^2+|v|^2)n(x,v) dx dv.

Then, whenever E is finite,

    integral |j|^2/n
       <=C_d [R^2 N+R^(2a) K^a M^a E^p].             (SMC1)

There is NO old-population velocity moment assumption.

Proof. At each observed x let M_x be the mass of the old velocity
measure before rational convolution. The pointwise kernel inequality

    |u| p_R(u)<=C_d R^(3/(d+3))
                              p_R(u)^(1-1/(d+3))

and concavity under the old conditional velocity measure give

    |Z_m(x,v)/m(x,v)|^2
        <=C_d R^(3a) [M_x/m(x,v)]^a.                (SMC2)

Here Z_m is the exact first-moment density of the rational noise.
Use `m>=n/K` and then, for each x, weighted Holder:

    integral n(x,v)^p dv
      <=[integral n(x,v)(R^2+|v|^2)dv]^p
          [integral (R^2+|v|^2)^(-p/a)dv]^a
      <=C_d R^(-a) E_x^p.                           (SMC3)

Indeed p/a=(d+1)/2 and the last integral is a constant times R^(-1).
Integrating M_x^a E_x^p in x and using a+p=1 bounds it by M^a E^p.
Thus the old posterior noise mean contributes at most the second term
in SMC1. Under the true new latent/noise law the rational observation
still has its original second moment d R^2. Conditional Jensen pays
the new posterior noise mean by d R^2 N. The squared difference of the
two posterior means proves SMC1. Zero spatial masses are ignored by
disintegration; a positive base spatial blur makes every displayed
Lebesgue-density formula literal.

## SMC2. The same observed entropy pays the spatial score

Let A be the spatial inverse-covariance trace in GRF/RFE. The exact
Gaussian relative-score estimate and REG mass correction give

    integral n |grad_x log(1+n/m)|^2
                           <=C A(F+2N+M/e).

Cauchy--Schwarz with SMC1 and Young therefore yield, for every eps>0,

    |P_R| <= eps F/h+eps(2N+M/e)/h
       +C_(d,eps) h A [R^2 N+R^(2a)K^a M^a E^p].    (SMC4)

For the physical cap K=1/h the second debt becomes
`C R^(2a) h^(1-a) A M^a E^p`. This improves the previous cap exponent
2/3 to 2/(d+3), in exchange for a recent-population second moment.
It makes no use of a full phase density or a derivative of the kernel.

## SMC3. The required recent moment is paid by the actual source

Use the inherited finite-upper-q reduction, so the actual even velocity
row has zero drift and a uniform second jump moment

    integral |w|^2 K_t(w)dw<=C_2.

This is an additional hypothesis here; the unrestricted full stable
large-jump tail does NOT have a second moment. The finite A channel
has bounded rate and bounded second mark moment. Accepted birth weights
are nonnegative, bounded by a structural constant, and vanish unless
the PRE-jump source velocity satisfies |V_(s-)|<=B_0. Their receiving
source measure S_s therefore obeys

    mass(S_s)+integral |v|^2 S_s(dx,dv)<=C_(B_0).

Let the actual recent population be

    nu_h(t)=Law weighted by
       h^(-1) sum_(accepted births s<=t) b_s exp(-(t-s)/h).

After any actual birth stopping time s, the true remaining velocity
increment is a square-integrable martingale with conditional bracket
at most C_2(t-s). Localization from its finite post-jump velocity gives

    E[|V_t|^2 | F_s]<=|V_s|^2+C_2(t-s).

This estimate retains arbitrary predictable future row response.
Apply it to each birth term, then use its genuine compensator and
the receiving source bound. Exponential age integration gives

    mass(nu_h(t))+integral |v|^2 nu_h(t)
                               <=C_(B_0)(1+h),     0<h<=1. (SMC5)

No Markov property, initial velocity moment, or independently translated
Palm future is used. The initial law may have infinite second moment:
only cohorts born from the bounded-velocity source enter SMC5. If past
labels are retained, SMC5 is an estimate after averaging those labels;
it is not asserted uniformly in every conditional source history.

## SMC4. Future Gaussian clocks and the improved lag threshold

Use PWT physical weights and an independent auxiliary future clock on
(s,s+ell]. Retain only its bounded upper-q range, with all its lower
small-q activity. DGI's full-clock positive definiteness and inverse
moments remain available. For the fixed temperature tau in (0,1],

    E_clock A^2<=C tau^(-2) ell^(-2b),
    b=2+2/sigma.

The total retained q mass Q has all positive moments on ell<=1,
uniformly bounded there: its exponential moment follows directly from
the Poisson formula for the bounded-q Levy measure. The velocity
covariance is bounded by tau Q times a structural constant.

At a fixed current pair let

    E_0=integral [|v|^2+(d+1)R^2] nu_h(s)(dx,dv).

After the future Gaussian and rational observations, the E in SMC1 is
exactly E_0+N tr(Sigma_vv), with the harmless obvious convention if a
separate additional velocity covariance is included. Since p<1,

    E^p<=E_0^p+C N^p tau^p Q^p.

Cauchy--Schwarz using the higher inverse moment and Q's positive moments
therefore gives

    E_clock[A E^p]
                    <=C tau^(-1) ell^(-b)(E_0^p+N^p). (SMC6)

This step does NOT assume independence between A and the same clock's
velocity covariance. Only the current physical pair is independent of
that future clock. A base spatial Gaussian lowers A and leaves the
velocity second moment unchanged.

Average SMC4, set K=1/h, and use SMC6. Past-label averages are paid by
`M^a E_0^p<=a M+p E_0` and `M^a N^p<=a M+p N`. The old mass is between
one and two, and SMC5 pays the average recent mass and E_0. Thus

    E_labels,clock |P_R|
       <=eps E_labels,clock F/h+C_(eps,R,B_0)/h
          +C_(eps,R,B_0) tau^(-1) h^(1-a) ell^(-b).  (SMC7)

Consequently the last term is at most C/h whenever

    ell >=c h^((2-a)/b),
    a=2/(d+3), b=2+2/sigma.                         (SMC8)

Compared with RFE, this permits a smaller positive lag. It still has
ell/h tending to infinity and leaves a nonintegrable inverse-covariance
debt as ell decreases to zero at fixed h.

## SMC5. Exact unresolved transfer

SMC uses a genuine available source premise: bounded receiving second
moments follow from the bounded pre-velocity carrier and the actual
finite-upper-q dynamics. It does not shrink R or change the source
geometry. It supplies a strict entropy-coefficient current estimate
at the lag in SMC8 with a controlled 1/h remainder.

The signed PWT relation still contains the difference between terminal
tilted heat loss and current vertical heat loss when transferring this
estimate to the physical diagonal. SMC proves no bound for that
difference and no uniform spatial-blur limit at fixed h. Those remain
the precise obligations before this estimate can be used as RAC/RDG's
critical current gate.

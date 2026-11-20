# Power-feature coarse receivers and the remaining noise-scale gate

Date: 20 November 2026. Author: `/root/duality_bridge`.

Status: exact conditional coarse lower bound and a limitation of the
current absolute upper certificates. This does not give a lower bound
on the true error, a target counterexample, or a proof that every
parameter choice fails.

## C1. Same observed receiver measure

Use `F(H)=(1+tau H)^(-p)`, p,tau>0, and
`Phi_k(a0,a1)=(a0^(-k)+a1^(-k))^(-1/k)`, k>0, with p k<=1.
Let K be one common actual observation channel, let mu_i be its two
raw current subpopulations, and let gamma be a common output measure:

    gamma<=K mu_i,  i=0,1,   m=gamma(total)>0.

The heights H_i are the actual nonnegative CURRENT heights under
mu_i, and the output posterior mean h_i(y)=E_i[H_i|y] uses that same
subpopulation. Write

    J_gamma=sum_i int h_i(y) dgamma(y).

Conditional Jensen and monotonicity of Phi_k give, pointwise with
respect to any common dominating output measure,

    Phi_k(K(F(H_0)mu_0),K(F(H_1)mu_1))
      >=gamma_density [(1+tau h_0)^(p k)
                               +(1+tau h_1)^(p k)]^(-1/k)
      >=2^(-1/k) gamma_density
                          [1+tau(h_0+h_1)/2]^(-p).       (C1)

The second line is concavity of x^(p k). Applying Jensen once more
under gamma/m proves the exact receiver-relative lower bound

    int Phi_k(K(F(H_0)mu_0),K(F(H_1)mu_1))
      >=2^(-1/k) m [1+tau J_gamma/(2m)]^(-p).           (C2)

No unweighted height divided by a rare mass is inserted. If these are
subpopulations of the full observed native pair, coordinatewise
monotonicity makes C2 a valid lower bound for the full pair as well.

## C2. Independent future-clock selection

The complete source
`research/2026-11-19-duality-regularisation/notes/challenge_current_target_coarse_future_clock_factorization.md`,
Git blob `920564c37cea40c3e54feb10de2f30563d8104c1`, was read. Its
current-height factorization applies without change to C2:

- omega is the actual common past-clock data at physical time t;
- xi is the independent STRICTLY FUTURE clock;
- a past set B has probability at least p0;
- for omega in B and xi in a future event E of probability pi, the
  actual two core output populations have a common component of mass
  at least b0>0;
- the raw core heights and measures depend on omega and current data,
  not on the independently selected future clock.

Let

    J_t=int_B sum_i int_core H_i dmu_i^omega dPi(omega).

The common measure can be chosen on B times E, with mass at least
`pi b0 p0`, and its height numerator is at most pi J_t. Consequently

    coarse risk(t)>=2^(-1/k) pi b0 p0
                 [1+tau J_t/(2b0 p0)]^(-p).             (C3)

The factor pi cancels from the receiver-height denominator. This
would generally be false for a future physical target height H(t+R)
that depends on xi; C3 is specific to the CURRENT target.

## C3. A full-phase event with its actual amplitude dependence

Fix 0<b<=1 and a small lag R. Require two separated future-clock
subintervals of length comparable to R each to contain one scalar
variance mark in

    [c/(b R^2), C/(b R^2)],

no other mark above a comparable threshold, and remaining clock mass
at most C'/(b R^2). For the stable variance index a=sigma/2, the two
mark intensities are each comparable to

    b^a R^(1+sigma).

The remaining small-mark mean divided by the threshold is of the same
order, so its good probability is uniformly positive for small R.
Poisson independence gives

    pi_R>=c b^sigma R^(2+2sigma).                      (C4)

On this event the inverse-sheared observation heat matrix satisfies

    c diag(I_d,R^(-2)I_d)<=b Sigma_R
                              <=C diag(I_d,R^(-2)I_d). (C5)

Its Gaussian kernels therefore admit a common output component of
structural mass b0 for any two original phase cores with bounded
diameter and raw masses bounded below. This is the same normalized
(x,Rv) Gaussian comparison as the source read above. The b dependence
belongs in C4; it has not disappeared.

The actual common-past core hypothesis must still be supplied from
the declared original realization. An unconditional core-mass bound
alone does not imply the conditional-on-the-same-clock statement.

## C4. Temporal form and true entropy normalization

If the same actual source law gives `J_t<=J_birth+A t`, C3--4 imply

    coarse risk(t)>=c 2^(-1/k)b^sigma R^(2+2sigma)
                       [1+C tau(J_birth+A t)]^(-p).    (C6)

With a physical weight `psi(t)=exp(-t/(4R))`, integrating t over a
fixed positive multiple of R yields, in the native own-birth limit,

    C_coarse^psi>=c 2^(-1/k)b^sigma R^(3+2sigma)
                                      (1+C tau A R)^(-p). (C7)

All positive constants require the same current law and core premises.

For total observed mass M, the exact global maximum is

    Phi_k(n0,n1)<=2^(-1-1/k)(n0+n1).                    (C8)

Indeed the minimum of n0^(-k)+n1^(-k) at fixed total mass occurs at
n0=n1. Thus an adverse terminal-age potential of width R is at most
`2^(-1-1/k) M R`, times its actual time weight. The factor 2^(-1/k)
in C7 cannot be removed while leaving it in C8 or in a fine/history
upper estimate. For k=1, C8 is the usual Brier upper bound M/4.

## C5. What the current absolute estimates do and do not show

The direct arithmetic-height bridge classifier and the frozen incoming
power classifier have the absolute mirror risk-log upper form

    C R/b int_z0^infinity [(1+tau z)^(-p)log(e+tau z)
                                         +(1+z)e^(-d z)] dz,
    R=exp(-sigma z0),   0<d<sigma.                     (C9)

Here the prefactor R represents a physical time weight of total mass
comparable to R; its exact mass must be retained in an application.
The full constant depends on fixed p,k and actual geometry. C9 is a
VALUE OF AN UPPER CERTIFICATE, not a lower bound on the true debit.

Changing p can improve its feature tail. It does not change the noise
moment range ell<sigma or the noise exponent d=ell(1-gamma). Relative
to the small-lag lower certificate C7, the retained noise certificate
has the ratio of powers

    R^(d/sigma)/R^(2+2sigma),                            (C10)

apart from its actual logarithmic and fixed-parameter factors. Since
d/sigma<1<2+2sigma, this particular small-R comparison does not close
merely by decreasing R with the remaining parameters fixed. The new
source/entrance results remove the former square-root capacity debit;
they do not automatically remove C9's noise term.

C10 is not an assertion about the true history/coarse ratio, nor does
it rule out a finite successful parameter choice, coupled choices,
retained-Fisher payment, a sharper receiver-specific classifier, or a
different geometric coarse construction. The next useful inequality
is a relative payment of this SAME noise/history contribution by the
positive original Fisher and the source reserve, or a sharper joint
geometry estimate that treats the actual coarse and history events
together. No strict gate or target resolution is claimed here.

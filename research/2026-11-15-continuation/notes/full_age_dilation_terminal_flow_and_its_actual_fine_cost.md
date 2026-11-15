# The full age-plus-dilation terminal flow and its actual fine cost

Date: 2026-11-15 UTC. Author: /root. Abbreviation: **GDF**, version 2.
Status: exact auxiliary calculation and conditional obstruction to one
repair; independent review requested. The target remains unresolved.

KCO's velocity bridge leaves terminal dilation. One can coevolve the
terminal under the FULL reference age-plus-dilation operator. The exact
normalizer is then transported rather than constant, and the terminal
expands to a fixed spatial scale. This note computes both effects. On
compact two-color phase mass the resulting risk again has a logarithmic
fine-prefix lower cost. The original constant fine budget does not
transfer to this different experiment.

## 1. Sources and exact coevolution

Use KCO v2, `7ea22b4fa7b4aa2a0b4716b7de911d9b9b84816e`, including
K_b=Q_(a,b)*K_a and A_a=L_0+(R_a-Id)/a. Use COF v1,
`5532ff28a3cc34892bb816c4f4af2ebf6cfdeb43`, for its elementary terminal
subsolution and coordinatewise Brier-density argument. The derivation
below is explicit; it does not infer a common observed-F channel from a
hidden-coordinate bridge.

Fix A>0, H>0, and a terminal spatial age b_*>A H^(sigma+1). Let
h_*(f)=exp(-<f>^beta), 0<beta<1. For 0<tau<=H set

    a=A tau,       eta=a tau^sigma=A tau^(sigma+1),
    h_eta=Q_(eta,b_*)*h_*,
    k_tau(W)=h_eta(tau W),
    Z_*(s)=(K_(b_*)*h_*)(s).

The kernel scaling and positive Fubini give the EXACT parent normalizer

    Z_tau(V):=int K_a(W-V)k_tau(W)dW
             =(K_eta*h_eta)(tau V)=Z_*(tau V).        (GDF1)

Consequently Z_tau is not constant along tau at a fixed original V.
It obeys the transport identity

    partial_tau Z_tau(V)=(V/tau).grad_V Z_tau(V).      (GDF2)

The scale covariance of the full conservative generator is

    (A_eta h)(tau W)=tau^(-sigma)A_a[h(tau dot)](W).

This follows separately for L_0 and for every probability resolvent in
KCO3: eta=a tau^sigma, and stable time scales by tau^sigma. Since
partial_eta h_eta=-A_eta h_eta and eta'=(sigma+1)A tau^sigma,

    partial_tau k_tau
       =(W/tau).grad_W k_tau-(sigma+1)A A_a k_tau.    (GDF3)

Thus GDF3 is the exact backward terminal equation for the full reference
age-plus-dilation flow. No stable core or resolvent receiver is omitted.

For an independent check, differentiate Z_tau=K_a*k_tau. The two
conservative age terms leave -sigma A A_a Z_tau. Integration by parts
in the dilation term gives

    K_a*(W.grad k_tau)(V)
          =V.grad Z_tau(V)-sigma P_a k_tau(V).

But A_a Z_tau=-P_a k_tau/a. The two P_a terms cancel exactly, leaving
GDF2. This cancellation checks the coefficient sigma+1 in GDF3.

## 2. The original parent law is preserved, but the fine scale changes

For any finite original measure mu on (X,V,I), define

    dN_tau=g(V)mu(dX,dV,dI)
              K_a(W-V)k_tau(W)dW/Z_tau(V),
    F=X+tau W.

The parent marginal is exactly g(V)mu. In actual spatial output
coordinates its conditional probability density is

    P_tau(X,V;F)
       =K_eta(F-X-tau V) h_eta(F-X)/Z_*(tau V).        (GDF4)

The terminal depends on the hidden X. In particular, it is not legitimate
to invoke the common observed-F bridge from COF for this experiment.
The lower-cost argument below does not need such a claim.

The relative first two derivatives of h_eta are bounded by the same
constants as h_*, by probability convolution. Hence those of k_tau are
bounded by C_j tau^j, and those of Z_tau by C_j tau^j. Also
Z_*(s) is comparable to <s>^-d. Therefore

    0<g(V)/Z_tau(V)<=C_H <V>^-sigma,

and this new physical ground has uniformly bounded first two logarithmic
derivatives and local translation ratios on 0<tau<=H. This is enough for
the pointwise RKP estimate, with the same actual frozen original row.
It is NOT a scale-tau moment estimate for F-X. Indeed
int k_tau=tau^(-d)int h_*, and the fixed-terminal moment argument of KCO
does not apply.

## 3. Complete characteristic formula

Use the same original population M_(T-tau), literal source, and fixed
Gaussian floor as the inherited native ledger; adding epsilon Z to F
does not change the following reference derivatives. Write

    b_tau(V)=g(V)/Z_tau(V),
    R=E_N(I-u(F))^2,
    L=int b_tau(V)p_a(W-V)k_tau(W)(I-u(F))^2
                                             dM_t dW dgamma(Z).

The posterior u is this complete experiment's own unrestricted Bayes
projection. Let J be its complete original reverse physical current
and S its literal source loss. The moving lower reference face and
ballistic y=W-V integration by parts contribute -(sigma+1)L/tau.
The remaining explicit ground derivative is

    partial_tau log k_tau(W)-partial_tau log Z_tau(V)
                      -((W-V)/tau).grad_W log k_tau(W).

Substitution of GDF2--3 gives the exact ledger

    R'=J-S-(sigma+1)L/tau
       +E_N[(V/tau).{grad_W log k_tau(W)
                          -grad_V log Z_tau(V)} (I-u)^2]
       -(sigma+1)A E_N[(A_a k_tau)/k_tau (I-u)^2].    (GDF5)

Thus the terminal dilation has not vanished without a replacement: a
parent/terminal score mismatch remains. Its V factor must be paid under
the actual law. Evenness does not set it to zero. The complete physical
current can be written by the RKP7 kernel identity; no extra posterior
negative forms may be appended to that already complete identity.

The exact terminal subsolution also gives a critical clock. If
L_0 h_*>=-C h_*, then L_0 k_tau>=-C tau^sigma k_tau. Applying KCO's
FULL resolvent lower bound at this scale yields

    -(sigma+1)A (A_a k_tau)/k_tau
          <=(sigma+1)r(C eta)/tau,
    partial_tau log E_1(C eta)
          =-(sigma+1)r(C eta)/tau.                   (GDF6)

This has the coefficient-one logarithmic critical behavior after
eta=A tau^(sigma+1). It does not pay the score mismatch in GDF5.

## 4. A compact-phase lower bound for the ACTUAL observation

Assume, explicitly, that the two weighted compact parent masses satisfy

    int_{|X|<=R_x, |V|<=R_v, I=i} g(V)dmu>=m_*>0,
                         i=0,1.                    (GDF7)

This is an assumption on the SAME parent measure used in GDF4. It is
not inferred here from a stopped source law or from a changed process.
Let E be any fixed finite output ball with positive volume. Fix delta
with 0<delta<=min(H,1). On the compact ranges in GDF7 and F in E, tau<=delta,
the kernel K_eta is bounded below by K_(b_*), whose minimum on the
resulting compact difference set is positive. Z_*(tau V) is bounded
above on the compact parent range.

The stable subsolution estimate proved in COF gives pointwise

    h_eta(f)>=h_*(f) E_1(Cb_*)/E_1(C eta).

The minimum of h_*(F-X) on the stated compact set is positive. Thus
GDF4, with its actual hidden-X terminal, satisfies

    P_tau(X,V;F)>=kappa/E_1(C eta),
        F in E, |X|<=R_x, |V|<=R_v.                  (GDF8)

If a fixed Gaussian floor epsilon Z is present, restrict |Z|<=1 and
take epsilon<=1. The same compact lower bounds apply to F-epsilon Z
and give GDF8 with a smaller positive kappa. No Gaussian moment or
changing epsilon along a characteristic is used for this lower bound.

Let p_0,p_1 be the COMPLETE colored output densities. GDF7--8 give
p_i>=kappa m_*/E_1(C eta) on E. The function xy/(x+y) is coordinatewise
increasing for nonnegative x,y. Hence the actual Brier risk obeys

    R_tau=int p_0p_1/(p_0+p_1)
             >=kappa |E|m_*/[2 E_1(C eta)]
             >=c/[1+log(1/tau)],     0<tau<=delta.   (GDF9)

Unbounded additional original parents and all original receiving tails
can only increase this lower bound; none have been removed from the
experiment.

Suppose GDF7 holds uniformly for the actual physical measures M_t on a
fixed positive-length interval J, and J+tau lies in the allowed horizon
range for tau<=delta. Positive Fubini and T=t+tau then yield

    int_(tau_f)^delta d tau/tau int_T R(T,tau)dT
       >=c |J| log[(1+log(1/tau_f))/(1+log(1/delta))]. (GDF10)

This grows without bound as tau_f decreases. Thus, under its explicit
compact-color premise, the full age-plus-dilation terminal experiment
cannot satisfy the constant native fine budget of the different KCO
velocity bridge. A fixed two-color compact atomic parent already
calibrates the failure. No assertion of a target counterexample follows.

## 5. Consequence for the active route

The proposed full terminal coevolution is now concrete and its failure
mode is identified: its exact normalizer is Z_*(tau V), its actual
characteristic retains the parent/terminal score, and its observation
has critical macroscopic mixing. A pure channel sign cannot be combined
with the old fine budget. Any repair must alter this fine cost or pay
the original CVP5 signed dilation by genuine native dynamics. The
coefficient-one clock alone is insufficient.

Version 1, `6cfe3e831f036f6a8099dd7bdea5fe05765969bb`, is preserved
in `../versions/full_age_dilation_terminal_flow_v1.md`. Version 2 makes
delta<=1 explicit, as requested in the spatial-worker review, so every
unshifted logarithm in GDF9--10 is in the stated positive domain. This
does not restrict the fine-scale obstruction or change its proof.

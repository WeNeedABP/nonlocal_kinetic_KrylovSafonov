# Reference propagation and genuine contacts at the native height scale

Date: 22 November 2026. Author: `/root`.
Identifier: **RCL35**. Status: written auxiliary theorem, independent audit requested.
This is a source-paid contact law over a constant kinetic reference. Its
contact phase is not asserted to follow the original dynamics. It does not
prove overlap of the two original populations or the target estimate.

## 1. Exact inputs and direction

Use the finite-stage envelope theorem
`contact_global_envelope_regularisation_and_deficit_price.md`, exact Git blob
`6f43b8bd441121bb327946470e9a6a07cb2aa831`, and its independent audit
`../audits/challenge_audit_global_envelope_regularisation.md`, exact
`ac33f13e35275f9292157babf78de6651e5710b7`.
For native source heights use the explicit hypotheses of ACH34 and CMF34;
the deductions below first state every needed premise abstractly.

Write Y=partial_t+Bz dot grad_z, beta=sigma/2 in (0,1), M=1,
Q(t)=q Qbar(t), and delta=1-U. On a bounded reference-source region O,
all genuine contacts must be legal for the original pointwise inequality.
Assume Qbar is positive definite, solves its transported matrix equation,
and its eigenvalues and velocity block are bounded on the time interval.
Let K0 bound the velocity block. Set

    H(t,z)=sum theta_i [B_G(t,y_i)+D_i(t,z)] >= 0

for a specified Borel active representation. The envelope theorem gives

    (-Y+L_lambda) delta <= A0 alpha
                  + C0 q^beta delta^(1-beta) - H,       (R1)
    C0=C(d,sigma)(Lambda-lambda) K0^beta.

This is the upper Dynkin inequality in REVERSED physical time. In
particular, if reference elapsed time is r, physical time is t0-r and
the phase drift is -Bz, with constant stable velocity row lambda.
No forward-in-Y deficit upper inequality is used.

Take an initial probability or subprobability measure supported in O.
Stop the reference at tau, the minimum of horizon h and its first exit
from O. Every jump exit uses the true global delta in [0,1]; freeze that
value after exit. Sources and H are integrated only before tau.
Let y0=E delta(t0,Z0). Then for 0<=r<=h,

    E delta(t0-(r wedge tau),Z_(r wedge tau))
      + E integral_0^(r wedge tau) H(t0-u,Z_u)du
       <= [(y0+A0 alpha h)^beta+C0 beta q^beta r]^(1/beta).
                                                               (R2)

The larger h in the constant forcing makes this a convenient uniform
bound rather than a sharp formula at r=0.

## 2. Justification of reference Dynkin and the nonlinear estimate

At a fixed classical stage, the envelope is locally Lipschitz in time
and C1,1 in phase. It is globally bounded. The local second difference
bound controls small velocity marks, and boundedness controls large
marks. Mollify on a slightly larger legal source region. The commutator
of an affine drift and convolution tends to zero locally, the constant
velocity jump operator commutes with convolution, and the bounded full
tail passes by dominated convergence. Stop first on compactly contained
regions and then exhaust O. Uniform convergence of the functions and
true stopped jump values gives Dynkin's inequality for delta.

The a.e. time/phase inequality is sufficient here: at every positive
reference time the constant kinetic stable process has a smooth phase
density. For completeness its Fourier transform is

    exp[-c_lambda integral_0^r |eta+u xi|^sigma du]

up to the affine initial translation and an immaterial sign of xi.
For r>0 the integral is bounded below by a positive r-dependent
constant times |eta|^sigma+|xi|^sigma. Its Fourier transform and all
polynomial multiples are integrable, proving the asserted smooth density.
The killed live measure is a submeasure of this law. Initial atoms cause
no difficulty because the initial value is retained explicitly.

Put y(r)=E delta_stopped and e(r)=E integral H. Dynkin gives

    y(r)+e(r) <= y0+A0 alpha r
                         +C0 q^beta integral_0^r y(u)^(1-beta)du, (R3)

by concavity and the fact that live delta is dominated by the nonnegative
frozen stopped value. With a subprobability initial measure, the same
Jensen estimate holds after adding missing mass at delta=0.
Let a=y0+A0 alpha h. The scalar comparison
phi(r)=[a^beta+C0 beta q^beta r]^(1/beta) solves
phi'=C0 q^beta phi^(1-beta), phi(0)=a.
Bihari's integral comparison gives y<=phi. Substituting this bound back
into (R3) gives y+e<=phi, proving (R2). If a=0 use a positive a-regularizer
and let it decrease to zero; no uniqueness at zero is asserted.

In particular, with constants depending only on beta and C0,

    y(r)+e(r) <= C [y0+A0 alpha h+q h^(2/sigma)].       (R4)

Thus the former constant-error price q^(sigma/2) is replaced by a price
linear in q after the actual deficit is propagated.

## 3. Match the quadratic to alpha

Suppose the ACTUAL initial source law has own original height expectation
at most C_H, G=exp(-alpha F/2), F>=0. Since U>=G,
y0<=alpha C_H/2. Choose

    q=a alpha,             a>0 fixed before alpha tends to zero. (R5)

Then the stopped reference satisfies

    E delta_stopped + E integral_0^tau H
          <= C alpha [C_H+A0 h+a h^(2/sigma)].          (R6)

This is an O(alpha) resource on this specified reference law. Unlike the
older constant-error scale ledger, it permits a quadratic of order alpha
without an exploding physical contact variance.

At each LIVE reference source select its genuine contacts and retain the
coupling between the reference phase z and contact phase y. The exact
contact identity gives

    sum theta_i (1-G(y_i)) <= delta(z),
    sum theta_i |Qbar(t)^(1/2)(y_i-z)|^2 <= 2 delta(z)/(a alpha). (R7)

Consequently at every elapsed time r<=h, on the live subprobability,

    E sum theta_i |Qbar^(1/2)(y_i-Z_r)|^2
             <= C [C_H/a+A0 h/a+h^(2/sigma)].          (R8)

Its time-integrated version has the additional factor h. This is a
bounded displacement resource, not a vanishing-alpha displacement claim.
The reference source is confined to O before the true stop. No individual
contact bound is asserted for an arbitrarily large exit receiver.

Assume in addition that G>=c_*>0 at ALL selected live contacts, with c_*
independent of alpha and the subsequent classical stage. Then

    F=-(2/alpha) log G <= (2/(c_* alpha))(1-G),

and hence the lifted genuine-contact law has

    E sum theta_i F(y_i)
            <= C/c_* [C_H+A0 h+a h^(2/sigma)].         (R9)

This is a structural bound for the unscaled own original height on the
new contact law, not only smallness of alpha F. The floor is an explicit
premise until checked from the chosen native fields and extension.

For the literal native polynomial-growth fields it has a concrete test:
JPE's individual contact localization and q=a alpha place all live
contacts over a fixed O in a phase ball of radius C_(a,O) alpha^(-1/2).
One must choose the classical source box to contain this ball at fixed
alpha. The literal formulas must then supply a uniform upper bound for
alpha F there. A coercive P of growth exponent beta_P<min(1,sigma) costs
alpha P=O(alpha^(1-beta_P/2)), while a sharp barrier of the stated form
alpha log(2+|z|)(1+|z|)^alpha costs O(alpha log(1/alpha)). These terms do
not themselves lose the floor. The precise native formula, approximation
error and global extension remain part of this application, not a new
unconditional hypothesis on the target solutions.

## 4. What the retained birth buys on this same contact law

The exponential chain remainder at an original contact is

    B_G(y)=integral [G(y+w)-G(y)-G(y) log(G(y+w)/G(y))] k(y,w)nu(dw).

For positive b,c, c-b-b log(c/b)>=(sqrt(c)-sqrt(b))^2, because
2b[sqrt(c/b)-1-log(sqrt(c/b))]>=0. Since 0<G<=1,

    Gamma_k(G)(y) <=4 B_G(y).                       (R10)

Thus (R6) pays the COMPLETE original squared jump energy integrated on
the lifted contact law, as well as its complete receiving gap, by O(alpha).
The actual original drift of G is -alpha G A_original/2+B_G, so its total
absolute drift is also O(alpha) when |A_original|<=A0 at the contacts.
No law is changed inside either original generator evaluation.

The contact law is a positive measure derived from a reference trajectory
and an active representation. It is not thereby a solution of the original
forward equation. In particular a source-current theorem requiring an
actual original occupation cannot be applied to it without deriving the
extra contact-transport current.

## 5. Exact remaining obligation

The reference field propagation, native-scale contact height, full original
contact energy and receiving gap are paid under the stated premises.
This moves beyond a formal scalar scaling observation. It does not close
the target: two different lifted contact measures can still encode the
two colours on disjoint fine spatial sets while sharing nearby barycentres.

The periodic stripe diagnostic in
`challenge_contact_source_periodic_stripe_diagnostic.md` explicitly warns
that contact-source inequalities alone lose the original equation away
contacts. A valid next step must derive and pay the transport current of
this contact selection, or couple this positive contact law with the
already-paid original-path source rather than replacing that source.

No new constant or regularity dependence is silently allowed in the target.
All comparisons are first made at a fixed alpha and a fixed classical
stage with legal contacts; approximation errors must be below the stated
alpha resource before taking the native limit.

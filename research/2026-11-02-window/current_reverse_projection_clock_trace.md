# The reverse source-tag projection has a trace on every continuous intrinsic clock

Date: 2026-11-02. Author: /root/signed_current, independently deriving
the trace proposed by /root and /root/direct_contact.
Status: full proof with an elementary averaging argument; independent
audit requested. The trace is TEMPORAL ALONG THE ACTUAL PATH. It does
not assign an arbitrary ordinary Borel value at an off-graph phase.

## RCT1. Audited reverse projection and its regulated version

Use the selected actual feedback law of EOS, the genuine constant
annular Poisson source, and ASP's exponential tag T_h. Fix h>0.
RTP, `root_reverse_tag_projection_time_regularity.md`, frozen
`eb034712ae07d5481443c6a227457cfae2921c55`, gives for each fixed b

 a_h(t,Z_t)=exp[(b-t)/h] M_t^b
          -h^(-1)integral_(t,b] exp[(s-t)/h]dN_s,   (RCT1)

at dt dP-almost every ordinary point, where
M_t^b=E[T_h(b)|G_t^b] is a martingale in decreasing physical time.
Its reverse regular version, with the physical left-limit convention
at source jumps, is regulated in physical time. Denote this version
by A_h^rev(t). It has finite L2 supremum on each fixed window: reverse
Doob pays M, and the explicit finite source count pays the FV term.
Finitely many windows cover the retained strip. The constants in this
existence assertion may depend on h; RTP supplies its sharper local
translation bound separately.

One can obtain the needed dt version without claiming that completing
the raw reverse filtration preserves every exceptional-time conditional
expectation. Apply the L2 martingale upcrossing/right-limit construction
on rational reverse times. The second moment is monotone and has only
countably many discontinuities, so the resulting regular martingale
agrees in L2 with the raw conditional martingale at almost every
deterministic time. That is exactly the dt dP equality used below.

For clarity, I independently audited RTP1--8. The affine reverse
formula and its subtraction are exact; the reverse L2 martingale
identity gives the telescoping delta bound; Poisson increment second
moments pay the explicit count term; overlapping windows avoid an
exp(T/h) in the stated translation estimate. The Gaussian root-freeze
estimate after a state-density cap uses only that translation bound
and the bounded-slope envelope. NO_GAP_FOUND in RTP's stated scope.

The proof below does not need optional-projection identities at every
reverse stopping time, and does not identify a raw future filtration
with a right-continuous enlargement at a singular stopping point.
It only uses the ordinary dt version RCT1, the regulated path version,
and EOS/SCF's already proved actual clock conditional independence.

## RCT2. An intrinsic future-increment averaging identity

Let A be any nonnegative continuous adapted intrinsic phase clock on
[a,b], with E A_b^2<infinity. Its increment A_(t+delta)-A_t is a Borel
function of the future phase segment. At ordinary deterministic t,
EOS therefore gives, for every bounded continuous state test phi,

 E[T_h(t)phi(t,Z_t)(A_((t+delta) wedge b)-A_t)]
   =E[a_h(t,Z_t)phi(t,Z_t)(A_((t+delta) wedge b)-A_t)]. (RCT2)

Unbounded future increments are admitted by truncation and L2
Cauchy--Schwarz. Replace a_h(t,Z_t) on the right by A_h^rev(t), which
is equal dt dP-almost everywhere, integrate t over [a,b] and divide
by delta. Fubini transforms both sides into integrals against dA_s
of the corresponding PAST time averages over
[(s-delta) vee a,s].

The actual T_h is cadlag. The reverse version A_h^rev is regulated,
and phi(t,Z_t) is regulated. These products have only countably many
path discontinuities. The continuous Stieltjes measure dA gives no
mass to any such pathwise countable set. At its remaining points the
past averages converge to the point values. The shrinking left-end
boundary contributes no atom because A is continuous.

The pathwise bound is a constant times

           [sup T_h+sup|A_h^rev|](A_b-A_a),

which is integrable by the L2 bounds. Dominated convergence yields

 E integral_a^b T_h(t)phi(t,Z_t)dA_t
       =E integral_a^b A_h^rev(t)phi(t,Z_t)dA_t.    (RCT3)

This identity alone identifies only a conditional STATE mean of the
reverse version. The next step is needed to obtain a pathwise trace.

## RCT3. Past and future averages agree at the continuous clock

Choose a jointly Borel ordinary version a_h(t,z), and define the two
time-average traces along the actual phase path, whenever they exist,

 L_h(t)=lim_(delta down 0) delta^(-1)
                      integral_(t-delta)^t a_h(s,Z_s)ds,

 R_h(t)=lim_(delta down 0) delta^(-1)
                      integral_t^(t+delta) a_h(s,Z_s)ds. (RCT4)

Use a countable sequence of positive delta and fixed interior buffers;
then exhaust the buffers. The first trace is measurable from the
actual past at t. The second is a Borel function of the actual future
PHASE segment, with no filtration augmentation or future marking
convention required.

Fubini gives a_h(s,Z_s)=A_h^rev(s) for Lebesgue-almost every s on
almost every path. Regulated paths therefore make both averages
exist away from the countable discontinuity set, with

          L_h(t)=R_h(t)=A_h^rev(t) for dA_t dP-a.e. (RCT5)

Changing the ordinary Borel version on an occupation-null set changes
neither time average. It follows that this is a canonical temporal
trace relative to the actual path and clock.

Normalize the finite clock measure E[dA_t] to a probability, ignoring
the trivial zero-mass case. SCF3 gives conditional independence of the
past and future under this clock sampling, given (t,Z_t). For any
bounded real function g, conditional independence applied to
g(L_h) and g(R_h), together with RCT5, gives

 E[g(A_h^rev)^2 | t,Z_t,clock]
       =E[g(A_h^rev)|t,Z_t,clock]^2.                (RCT6)

Thus its conditional variance is zero. A countable separating family
of bounded g shows that A_h^rev(t) is a Borel function of the clock
phase state, dA_t dP-almost everywhere.

Combining that state measurability with RCT3, first for continuous
state tests and then by equality of finite Borel measures, identifies
the function as the actual clock conditional mean of the tag:

 b_h^A(t,z)=E_clock[T_h(t)|t,Z_t=z],

             A_h^rev(t)=b_h^A(t,Z_t)
                              for dA_t dP-a.e.     (RCT7)

This proof retains the actual source history. It does not equate two
different past bridges merely because their future kernels agree.
Instead the common regulated projection has both a past and a future
time-average trace, and conditional independence makes that particular
trace state measurable.

## RCT4. Full pressure, marked partners and convex functions

Take A to be the full conditional weighted meeting clock. It is
intrinsic, continuous and L2 in the AES/WCP scope. RCT7 identifies
GCD's full-pressure phase mean b_(T_h), including off-anchor and
singular pressure, as the temporal trace A_h^rev on each actual path.
The same argument applies to every bounded partner-path marked clock;
its first-segment locality and L2 domination are unchanged.

Consequently the fixed-gap signed tag current has the exact alternative
representation

 integral phi chi(W)(T_h-T'_h)/W dLambda
   =integral phi chi(W)
           [A_h^rev(t,omega)-A_h^rev(t,omega')]/W dLambda, (RCT8)

with the actual path traces and actual phase pair. The gap cutoff
still pays absolute integrability. No velocity modulus of the trace
is inferred from its temporal semimartingale representation.

For a convex function Psi for which the indicated clock integrals
are finite, conditional Jensen and RCT7 give

 integral Psi(b_h^A)dnu_A
        =E integral Psi(A_h^rev)dA
        <=E integral Psi(T_h)dA.                   (RCT9)

Equality of the first two terms is a trace statement, not a new
ordinary value on an off-graph phase. The final inequality need not
be equality. Its use with an unbounded Psi requires the actual
label/clock moment payment; the L2 bounds on A and T separately do
not automatically pay every nonlinear clock integral.

## RCT5. The exact remaining issue in RID and entropy pairing

RTP controls time increments of A_h^rev along actual ordinary paths.
RCT gives this process a legitimate value on pressure clocks. RID,
however, pairs the current with a derivative in the MASS variable.
Its oriented interval compares a receiving rank R_t with the FROZEN
birth rank R_tau at the same later time. The quantile path at that
frozen rank is not an actual phase martingale path, so RTP's estimate
does not control that second receiving trace.

In particular neither RCT7 nor the reverse semimartingale property
supplies a bound for [b_h^A(t,x,v)-b_h^A(t,x,v')]/(v-v'), nor for
partial_r log(1+a_h). A continuous clock avoids the projection's
countably many time jumps; this does not make it avoid singular
pressure or grant regularity in velocity or rank. The nonlinear RID
pairing remains a separate obligation.

Source counts themselves are discontinuous clocks, so the argument
does not replace their postjump conditional mean by RCT7. Their
actual +1/h tag jump and SCF's reverse jump-square term remain.

Dependencies: RTP and ASP for the regulated reverse version; EOS and
SCF for ordinary-time and clock past/future conditional independence;
AES/WCP/GCD for the admissible actual pressure clocks; RID for the
remaining receiving-rank pairing. All objects refer to one selected
actual law.

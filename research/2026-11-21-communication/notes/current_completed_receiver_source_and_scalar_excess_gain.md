# CSG36 — Completed receiving source plus the true scalar excess

21 November 2026. Author: `/root/contact_current`.
**Exact auxiliary positive-current gain; independent audit requested.**
This removes one particular high/low sending-height imbalance from the
completed source comparison. The actual selected rate and output-ratio
mass remain in the conclusion. No normalized copy-clock bound or target
resolution is claimed.

## 1. Exact scalar objects

Use the DHC36 weight

    g(U)=T(1+epsilon U)/T(1),
    T(u)=int_u^infinity exp[-exp(r)]dr,
    Q=exp(1+epsilon U),
    b=-g'(U)/g(U)=epsilon kappa(Q),  Q<=kappa(Q)<=Q+1.

For a true positive observer ratio r=K_post/K_pre put A=log r and

    F_U(A;Y)=r g(Y)/g(U)-1+b(Y-U),  Y>=0,
    f_U(A)=min_(Y>=0)F_U(A;Y),
    R_U(A;Y)=F_U(A;Y)-f_U(A)>=0.                      (C1)

All heights in this note are actual heights. The minimum only defines a
scalar lower bound; it does not choose a physical receiving law. In the
application U is the completed height and Y is its TRUE receiving value.

For theta>=0 define

    G_theta(U,A)=min_(Y>=0)[R_U(A;Y)+theta bY].          (C2)

The function being minimized is strictly convex and coercive. Its unique
minimizer has the exact formula

    Q_theta=max(e,Q+A-log(1+theta)),
    Y_theta=[log(Q_theta)-1]/epsilon.                  (C3)

Indeed its interior derivative equation is

    r[-g'(Y_theta)]/g(U)=(1+theta)b.

The DHC inverse derivative converts this to
exp(1+epsilon Y_theta)=Q+A-log(1+theta); a nonpositive
interior candidate is replaced by the true boundary Y=0.

## 2. All-ratio source/excess identity

The envelope derivative is bY_theta, including the continuous transition
to the boundary minimizer. Since G_0=0, one has exactly

    G_theta(U,A)
      =(b/epsilon) int_0^theta
          [log(max(e,Q+A-log(1+s)))-1]ds.              (C4)

The minimizer is nonincreasing in theta, hence

    theta bY_theta<=G_theta(U,A)<=theta bY_0.          (C5)

These formulae retain all real A, including arbitrarily negative ratios
and every constrained boundary case. Equivalently, direct substitution
in the DHC minimum gives

    G_theta=(1+theta)f_U(A-log(1+theta))-f_U(A)
                         +theta(1+bU).                (C6)

Formula C4 is preferable when differences of large terms in C6 would
obscure positivity. In particular, every true receiving Y obeys

    R_U(A;Y)+theta bY>=G_theta(U,A)>=0.                (C7)

No expectation, independence, or moment bound is needed for this scalar
statement. Expectations of its nonnegative terms use monotone limits.

## 3. A high-sending-height gain with only a lower ratio restriction

Suppose an actual original height H is nonnegative and U>=H. Use the
logarithmic sending factor

    w(H)=1/(1+H),        theta=eta w(H),  eta>0.        (C8)

Assume

    U>=1,     epsilon U>=2log 2,
    Q>=4log(1+eta),     A>=-Q/4.                       (C9)

There is NO upper restriction on A. Since theta<=eta, for 0<=s<=theta

    Q+A-log(1+s)>=Q/2.

Consequently C3 gives

    Y_s>=U-(log 2)/epsilon>=U/2.

As U>=H, one also has theta>=eta/(1+U). Therefore C4 yields

    R_U(A;Y)+eta bY/(1+H)
       >=eta bU/[2(1+U)]>=eta b/4                     (C10)

for EVERY true receiving Y>=0. The large-height threshold is finite for
each fixed eta,epsilon. It is not sent to infinity without its parameter
dependence. A small receiving Y cannot avoid C10: it then pays through
the true scalar excess. A large receiving Y pays through the completed
source. Thus this estimate does not require matching a high sending b
to another colour's possibly much smaller b.

More generally, if 0<w<=w_* and U w>=c_*>0 on a declared source set,
the same proof gives G_(eta w)>=eta b U w/2 whenever
epsilon U>=2log2, Q>=4log(1+eta w_*), and A>=-Q/4.
This is the interface for a separately proved sublinear reservoir; it
does not establish that reservoir or its actual future potential.

## 4. Extraction from the unchanged full physical current

Fix a physical source and artificial output, and write

    W=beta_i(y)g(U)K_pre>=0.

The full original physical current has the exact decomposition

    W F_U(A;Y)=W f_U(A)+W R_U(A;Y).                    (C11)

The first term is estimated against the FULL even original row, for
example by DHC/BHC. Only the nonnegative second term is restricted to a
selected subchannel. No even-row claim is applied after subtracting that
channel.

Suppose an actually proved completed-height source is

    dU<=[A_0-eta Bbar]dt+dM,
    Bbar=j(V)w(H) int rho(u) E[U_post|past,u]du,         (C12)

with its real decreasing compensator, all receiving history, and the
true physical subchannel j(V)rho(u)du. This is the SRP36 interface. The
positive source in the g(U)K current is exactly W eta b Bbar.

Select from C12 only marks for which the last condition in C9 holds;
the other conditions in C9 are sending conditions. Add their selected
WR term from C11. Integrating C10 against the SAME actual post-height
kernel gives

    selected true excess + completed source
       >=(eta/4) W b(U) j(V)
           int rho(u) 1_{log(K_post/K_pre)>=-Q/4}du     (C13)

on the high-height source set C9. Source outside the selected set is
nonnegative and may be retained. The formula applies equally to an
output-velocity-indexed completed height, with that output parameter
held fixed throughout each actual receiving law.

For BHC's normalized bridge P_i, summing the source/output factors W
turns the right side into

    (eta E/8) sum_i E_(P_i)[
       b(U_i) j_i(V_i) 1_(high U_i)
       int rho_i(u)1_(log r_i>=-Q_i/4)du].              (C14)

All j factors and all actual ratio-set masses are literal. They are not
replaced by 1/h or by a fixed positive probability. The two colours can
use different channels for C14, since it is a one-colour scalar payment;
a separate native common-receiver comparison still requires its SAME
rho and its original carrier compatibility.

If a native pair source is also used, allocate disjoint fractions before
adding the two lower estimates. For instance reserve half of the actual
excess and half of the source for C13, obtaining half its gain, and use
only the other half elsewhere. The source or excess is never counted
twice.

## 5. Scope and the remaining quantitative gate

This argument specifically uses Y=U_post in C12. A source paying only
the ORIGINAL H_post cannot be substituted when U_post=H_post+eta P_post.
A separate proved conversion is needed in that case. SRP supplies the
matching receiving variable; TRP by itself does not.

The contribution C14 controls a large-height colour on its own, even
when another colour has small height and therefore a small tangent
coefficient. It leaves two real losses: the original selected rate may
be small at far observation outputs, and its actual postmark observer
ratio may fail the stated lower restriction. Low sending heights are
also outside C9. Their contribution remains in the full BHC current;
it is not discarded by the theorem.

An exact original-row/copy comparison still must pay those complementary
parts and every true exit or terminal-potential face. C14 alone does not
make the positive source a structural fraction of E log(1/E)/h.

## Exact provenance

- DHC36, `particle_double_exponential_height_conjugate_and_noise_cap.md`,
  blob `a2bf61c777c231a1b5c5f92b8d54f568c185e086`, provides the weight and
  exact original receiving conjugate. Its independent audit is
  `df59e3823658458ec4c20679d2920fcecbcc605b`.
- SMH36, `current_scalar_minimum_rate_hellinger_excess.md`,
  blob `f4dd134705fffd3a8ce2d75289a15a527539f608`, root audit
  `51136084b67939299f4aa34bd57adab54221d4a2`, fixes the true scalar excess.
- BHC36, `current_balanced_hellinger_physical_current_and_height_ledger.md`,
  initial frozen blob `36d56d0cfcb04517bee2f14d2ddb11d382bf7fd4`, supplies
  the complete current and balanced bridge normalization used in C14.
- SRP36 v2, `direct_self_completed_receiver_potential.md`, announced
  frozen blob `39e9e09b630260025d87780473b27827a26996c5`, is the declared
  actual-source interface C12. Its existence/limits are a separate
  theorem and are not reproved by this scalar calculation.

`/root/height_particles` identified the distinct sending-coefficient
imbalance as a caution for the balanced source. The present combined
source/excess calculation is a partial repair of that precise issue.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.

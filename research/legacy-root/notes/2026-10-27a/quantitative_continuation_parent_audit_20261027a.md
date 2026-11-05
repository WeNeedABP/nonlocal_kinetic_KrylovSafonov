# Parent reconstruction of the structural order-continuation radius

Date2026-10-27. Reviewer /root, separate from the QOC author.
Candidate: quantitative_order_continuation_radius_20261027a.md, substantive
version a16a82478a9de4c5cff30a9a867580817b200959.
Scope: QOC1–QOC5, including quantitative envelope jets, the finite-scale
weighted pair, parameter perturbation powers, and the logical endpoint
countermodel. Verdict: NO_GAP_FOUND in this stated quantitative openness
result. This is written scrutiny, not formal verification or target closure.

## QPA1. Structural jets are available for the normalized profile

The weighted pair normalization gives a C^alpha(d_sigma) modulus with
structural constant on every fixed finite scaled box. On a box with
|v|=O(R), the central shear adds at most O(R|delta t|), so the Euclidean
C^kappa bound with kappa=alpha/(1+b) and crude coefficient K R^2 is valid.
Multiplying by a smooth velocity cutoff retains this global modulus and
makes the profile bounded on the complete receiving-velocity strip.

For the group envelope, minimizing shifts have size at most
K(R^alpha epsilon)^(1/2). On |t|<=K R^b their Euclidean effect is at most
K R^b times this. The displayed epsilon therefore makes the value error
O(tau). Quotient-cost derivatives give Lipschitz and semiconcavity bounds
at most B=K tau^(-2/kappa) R^(4/kappa+4b+4). This includes the powers of t
and is uniform in absolute velocity, as required by the SNR quotient.

The JSR error Csc^(sigma/2)(L delta)^(1-sigma/2)+L delta is bounded by
K B delta^(1-b/2), since both L,Csc<=B and delta<1. Thus the chosen
mollifier radius yields source error O(tau). The smooth Hessian is bounded
by K R^alpha delta^-2. The product cutoff's cross term contains
||D_v g||/R_cut, but ||D_v g||<=K R^alpha delta^-1; it too is below the
chosen jet overestimate. All powers fit within the displayed P. No
uncontrolled derivative of the original solution survives.

## QPA2. Tail, time-cap, and source scaling

The normalized pair can be moved backward at fixed x,v by m0: its velocity
is bounded, and the kinetic modulus controls the resulting central-shear
distance by K m0^kappa. Choosing m0 structurally keeps its value gap>=3/4
and supplies a genuine future margin for TVA. There is no assumed forward
extension of the original selected later point.

On the order-sigma0 cylinder of radius R, the condition
|sigma-sigma0| log R<=c makes both kinetic geometries comparable at this
finite scale. All receivers up to8R stay in the weighted controlled region
once R_*>=K R. Beyond that region the original global bound, divided by the
pair amplitude, gives A^-1 R_*^-sigma<=K M^-1 R_*^(alpha-sigma).
This is bounded by K R^(alpha-sigma), since alpha<a<=sigma.
Consequently cutoff error is precisely of the stated order, with no
omitted large-velocity tail.

After TVA constructs W at sigma0, the known beta estimate on a radius-R
cylinder gives R^-beta times the solution norm and R^sigma0 times the
source. The tail part is K C0 R^(alpha-beta+sigma0-sigma), and finite-scale
order comparability removes its extra exponent. Other source terms were
bounded more crudely by K C0 R^b times the source. These are valid upper
bounds and reproduce QOC4.3.

## QPA3. Constants and the strict exponent debit

With R=(K C0)^(1/(beta-alpha)) and tau=c C0^-1 R^(-b-1), the perturbation
term is at most
K c^-P C0^(P+1) R^(b+P(b+2)) |sigma-sigma0|.
Thus QOC4.5 is sufficient. The proposed Q exceeds
b+P(b+2)+(P+1)(beta-alpha), because beta-alpha<1; increasing K absorbs
all remaining fixed factors. M>=K C0 R^b also implies R_*>=K R since
b>alpha. The contradiction gives the displayed quantitative seminorm bound.

For exponent debit eta in(0,1), e^(-1/eta)<=eta/e. Since K Cj>=e and
Q>=1, the literal sufficient radius supplied by this rule is bounded
by e^(-1/eta). Summing only those guaranteed radii therefore spends at
most total exponent debit divided by e. This says nothing about the
true maximal good-parameter neighborhood.

The abstract data beta=g and C=exp(g^-2) are indeed compatible with every
local guarantee near g=0: delta<=eta/e keeps neighboring beta>=alpha,
while log of the allowed constant is at least g^-3 and dominates the
neighbor's O(g^-2) value for g<1/4. This logical example is not a PDE
construction. It correctly shows that these quantitative bounds, without
another input, do not exclude a positive bad endpoint.

The elementary smooth-test parameter lemma is also recorded, with varying
ellipticity bounds and an endpoint transfer criterion, in
parameter_continuity_and_endpoint_criterion_20261027a.md.

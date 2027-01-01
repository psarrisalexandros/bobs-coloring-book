require 'xcodeproj'
p = Xcodeproj::Project.new('T.xcodeproj')
t = p.new_target(:ui_test_bundle, 'T', :ios, '16.0')
t.add_file_references([p.new_file('Touch.swift')])
t.build_configurations.each { |c| c.build_settings.merge!('PRODUCT_BUNDLE_IDENTIFIER' => 'test.touch', 'GENERATE_INFOPLIST_FILE' => 'YES', 'SWIFT_VERSION' => '5.0', 'CODE_SIGN_IDENTITY' => '-', 'CODE_SIGN_STYLE' => 'Manual', 'TARGETED_DEVICE_FAMILY' => '1,2', 'PRODUCT_NAME' => 'T') }
p.save
s = Xcodeproj::XCScheme.new; s.add_test_target(t); s.save_as('T.xcodeproj', 'T')
